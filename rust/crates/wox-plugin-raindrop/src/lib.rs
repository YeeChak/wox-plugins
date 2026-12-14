include!("../../common.rs");
fn credentials(c: &Context, a: &WoxApi) -> (String, String) {
    (
        "https://api.raindrop.io/rest/v1".into(),
        a.get_setting(c, "apiToken").trim().into(),
    )
}
fn permission(_: &Host, _: &mut Vec<QueryResultAction>) {}
#[derive(Default)]
struct Extra {
    last: String,
}
fn images(_: &Host, _: &mut Store) {}
fn col(v: &V) -> i64 {
    v["collection"]["$id"]
        .as_i64()
        .or_else(|| v["collectionId"].as_i64())
        .unwrap_or(-1)
}
fn index(data: &mut V, v: &V, trash: bool) {
    let Some(id) = v["_id"].as_i64().map(|i| i.to_string()) else {
        return;
    };
    let (dest, other) = if trash || col(v) == -99 {
        ("trash", "items")
    } else {
        ("items", "trash")
    };
    if let Some(map) = data[other].as_object_mut() {
        map.remove(&id);
    }
    data[dest][id] = v.clone();
}
const PAGE_SIZE: usize = 50;
const MAIN_PAGES: usize = 20;
const TRASH_PAGES: usize = 4;
fn has_next_page(trash: bool, pages_read: usize, received: usize, count: Option<u64>) -> bool {
    let limit = if trash { TRASH_PAGES } else { MAIN_PAGES };
    pages_read < limit
        && received == PAGE_SIZE
        && count.is_none_or(|n| n > (pages_read * PAGE_SIZE) as u64)
}
struct SyncJob {
    data: V,
    full: bool,
    stage: usize,
    page: usize,
}
impl SyncJob {
    fn start(old: &V, full: bool) -> Self {
        let mut data = if full {
            json!({"items":{}})
        } else {
            old.clone()
        };
        data["folders"] = json!({});
        data["trash"] = json!({});
        Self {
            data,
            full,
            stage: 0,
            page: 0,
        }
    }
    fn step(&mut self, h: &Host, old: &V) -> PluginResult<bool> {
        if self.stage < 2 {
            let r = h.fetch(["/collections", "/collections/childrens"][self.stage])?;
            for v in r["items"].as_array().ok_or_else(|| h.tr("error"))? {
                if let Some(id) = v["_id"].as_i64() {
                    self.data["folders"][id.to_string()] = v.clone()
                }
            }
            self.stage += 1;
            return Ok(false);
        }
        let trash = self.stage == 3;
        let collection = if trash { -99 } else { 0 };
        let r = h.fetch(&format!(
            "/raindrops/{collection}?page={}&perpage={PAGE_SIZE}&sort=-lastUpdate",
            self.page
        ))?;
        let items = r["items"].as_array().ok_or_else(|| h.tr("error"))?;
        let mut known = false;
        for v in items {
            known |= old["items"][v["_id"].to_string()] == *v;
            index(&mut self.data, v, trash);
        }
        self.page += 1;
        if has_next_page(trash, self.page, items.len(), r["count"].as_u64())
            && (trash || self.full || !known)
        {
            return Ok(false);
        }
        self.stage += 1;
        self.page = 0;
        Ok(trash)
    }
}
fn folders(data: &V) -> Options {
    let mut result = vec![];
    if let Some(map) = data["folders"].as_object() {
        for (id, v) in map {
            let mut path = vec![s(v, "title")];
            let mut current = v;
            let mut seen = HashSet::new();
            while let Some(parent) = current["parent"]["$id"].as_i64() {
                if !seen.insert(parent) {
                    break;
                }
                let Some(p) = map.get(&parent.to_string()) else {
                    break;
                };
                path.push(s(p, "title"));
                current = p;
            }
            path.reverse();
            result.push((id.clone(), path.join(" / ")))
        }
    }
    result.sort_by(|a, b| a.1.cmp(&b.1));
    result
}
fn resolve(opts: &Options, raw: &str) -> Option<String> {
    let name = raw.trim();
    if name.is_empty() {
        return Some("-1".into());
    }
    if let Ok(id) = name.parse::<i64>() {
        return (id > 0 || id == -1).then(|| id.to_string());
    }
    let mut matches = opts.iter().filter(|(_, p)| {
        p.eq_ignore_ascii_case(name)
            || p.rsplit(" / ")
                .next()
                .is_some_and(|n| n.eq_ignore_ascii_case(name))
    });
    let first = matches.next()?;
    matches.next().is_none().then(|| first.0.clone())
}
fn fuzzy(text: &str, needle: &str) -> bool {
    let mut chars = text.chars();
    needle.chars().all(|c| chars.any(|x| x == c))
}
fn rank(v: &V, terms: &[String]) -> Option<i64> {
    let mut score = 0;
    for t in terms {
        let term = t.trim_start_matches('-');
        let weight = if let Some(tag) = term.strip_prefix('#') {
            list(&v["tags"])
                .iter()
                .any(|x| x.as_str().is_some_and(|x| x.to_lowercase() == tag))
                .then_some(70)
        } else {
            let mut weight = None;
            for (k, n) in [
                ("title", 90),
                ("domain", 75),
                ("tags", 65),
                ("link", 55),
                ("note", 45),
                ("excerpt", 40),
            ] {
                let text = if k == "tags" {
                    list(&v[k])
                        .iter()
                        .filter_map(V::as_str)
                        .collect::<Vec<_>>()
                        .join(" ")
                } else {
                    s(v, k).into()
                }
                .to_lowercase();
                let w = if text == term {
                    n + 20
                } else if text.starts_with(term) {
                    n + 10
                } else if text.contains(term) {
                    n
                } else if !t.starts_with('-') && fuzzy(&text, term) {
                    n / 4
                } else {
                    continue;
                };
                weight = weight.max(Some(w))
            }
            weight
        };
        if t.starts_with('-') {
            if weight.is_some() {
                return None;
            }
        } else {
            score += weight?
        }
    }
    Some(score)
}
fn search<'a>(data: &'a V, cid: i64, kind: &str, sort: &str, terms: &[String]) -> Vec<&'a V> {
    let bucket = if cid == -99 { "trash" } else { "items" };
    let mut rows: Vec<_> = data[bucket]
        .as_object()
        .into_iter()
        .flat_map(|m| m.values())
        .filter(|v| {
            (cid == -99 || col(v) != -99 && (cid == 0 || col(v) == cid))
                && (matches!(kind, "" | "all") || v["type"] == kind)
        })
        .filter_map(|v| rank(v, terms).map(|n| (v, n)))
        .collect();
    rows.sort_by(|(a, x), (b, y)| match sort {
        "title" | "domain" => s(a, sort).cmp(s(b, sort)),
        "-title" => s(b, "title").cmp(s(a, "title")),
        "created" => s(a, "created").cmp(s(b, "created")),
        "-created" => s(b, "created").cmp(s(a, "created")),
        _ => y.cmp(x).then_with(|| s(b, "created").cmp(s(a, "created"))),
    });
    rows.into_iter().map(|(v, _)| v).collect()
}
fn counts(data: &V) -> BTreeMap<String, usize> {
    let mut map = BTreeMap::new();
    for v in data["items"]
        .as_object()
        .into_iter()
        .flat_map(|m| m.values())
    {
        for tag in list(&v["tags"]).iter().filter_map(V::as_str) {
            *map.entry(tag.into()).or_default() += 1
        }
    }
    map
}
fn save_input(raw: &str, browser: &str) -> V {
    let mut link = browser.to_owned();
    let mut title = vec![];
    let mut tags = vec![];
    for word in words(raw) {
        if let Some(tag) = word.strip_prefix('#') {
            if !tag.is_empty() && !tags.iter().any(|t| t == tag) {
                tags.push(tag.to_string())
            }
        } else if web(&word).is_some() {
            link = word
        } else {
            title.push(word)
        }
    }
    json!({"link":link,"title":title.join(" "),"tags":tags})
}
fn payload(f: &Fields) -> Option<V> {
    let link = get(f, "link").trim();
    web(link)?;
    let id = get(f, "collection").parse::<i64>().ok()?;
    if id <= 0 && !matches!(id, -1 | -99) {
        return None;
    }
    let tags: Vec<_> = get(f, "tags")
        .split([',', '，'])
        .map(|t| t.trim().trim_start_matches('#'))
        .filter(|t| !t.is_empty())
        .collect();
    Some(
        json!({"link":link,"title":get(f,"title").trim(),"tags":tags,"collection":{"$id":id},"note":get(f,"note"),"excerpt":get(f,"excerpt")}),
    )
}
fn mutate(h: &Host, id: &str, body: V) -> PluginResult<V> {
    let (method, path) = if id.is_empty() {
        ("POST", "/raindrop".into())
    } else if id.parse::<u64>().is_ok() {
        (
            if body.is_null() { "DELETE" } else { "PUT" },
            format!("/raindrop/{id}"),
        )
    } else {
        return Err(h.tr("invalid"));
    };
    if let Some(link) = body["link"].as_str() {
        if web(link).is_none() {
            return Err(h.tr("invalid"));
        }
    }
    let r = h.request(&path, method, &body)?;
    DB.with_borrow_mut(|db| {
        if method == "DELETE" {
            for k in ["items", "trash"] {
                if let Some(m) = db.data[k].as_object_mut() {
                    m.remove(id);
                }
            }
        } else {
            index(&mut db.data, &r["item"], false)
        }
    });
    h.changed();
    Ok(r["item"].clone())
}
fn editor(h: &Host, v: &V, id: String, cid: &str, opts: &Options) -> QueryResultAction {
    let tags = list(&v["tags"])
        .iter()
        .filter_map(V::as_str)
        .collect::<Vec<_>>()
        .join(", ");
    let fields = vec![
        h.field("link", s(v, "link"), 1),
        h.field("title", s(v, "title"), 1),
        h.field("tags", &tags, 1),
        h.select("collection", cid, opts),
        h.field("excerpt", s(v, "excerpt"), 4),
        h.field("note", s(v, "note"), 6),
    ];
    h.form(
        if id.is_empty() { "details" } else { "edit" },
        fields,
        move |h, f| mutate(h, &id, payload(f).ok_or_else(|| h.tr("invalid"))?).map(drop),
    )
    .with_hotkey("ctrl+e")
}
fn bookmark_icon(domain: &str) -> WoxImage {
    // Only send a validated public DNS name to the favicon service. IDNA
    // normalization leaves only URL-safe ASCII label characters.
    let Ok(url::Host::Domain(host)) = url::Host::parse(domain) else {
        return plugin_icon();
    };
    let host = host.strip_suffix('.').unwrap_or(&host);
    if !host.contains('.')
        || host.len() > 253
        || ["localhost", "local", "internal", "home.arpa"]
            .iter()
            .any(|suffix| {
                host == *suffix
                    || host
                        .strip_suffix(suffix)
                        .is_some_and(|prefix| prefix.ends_with('.'))
            })
        || host.split('.').any(|label| {
            label.is_empty()
                || label.len() > 63
                || label.starts_with('-')
                || label.ends_with('-')
                || !label
                    .bytes()
                    .all(|b| b.is_ascii_alphanumeric() || b == b'-')
        })
    {
        return plugin_icon();
    }
    WoxImage::url(format!("https://rdl.ink/favicon/{host}"))
}
fn bookmark(h: &Host, v: &V, opts: &Options, default: &str, trash: bool) -> QueryResult {
    let id = v["_id"].to_string();
    let link = s(v, "link");
    let title = if s(v, "title").is_empty() {
        link
    } else {
        s(v, "title")
    };
    let md = format!(
        "[{}]({})",
        title.replace('[', "\\[").replace(']', "\\]"),
        link.replace(')', "%29")
    );
    let mut actions = vec![
        h.open(link.into()),
        h.copy("action_copy_url", link.into()),
        h.copy("action_copy_md", md.clone()),
        h.copy("action_copy_title", title.into()),
    ];
    if let Some(i) = ["open", "copy_url", "copy_md", "copy_title"]
        .iter()
        .position(|k| *k == default)
    {
        if i != 0 {
            actions[0].hotkey = "ctrl+o".into();
        }
        actions.swap(0, i)
    }
    actions.push(editor(
        h,
        v,
        id.clone(),
        &if trash {
            "-99".into()
        } else {
            col(v).to_string()
        },
        opts,
    ));
    let star = v["important"] == true;
    let target = id.clone();
    actions.push(
        h.action(if star { "unfavorite" } else { "favorite" }, move |h| {
            mutate(h, &target, json!({"important":!star})).map(drop)
        }),
    );
    actions.push(h.remove(id.clone()));
    let mut preview = format!("## {md}\n\n{}\n\n{}", s(v, "excerpt"), s(v, "note"));
    if let Some(u) = web(s(v, "cover")) {
        preview.push_str(&format!("\n\n![]({u})"))
    }
    let tags = list(&v["tags"])
        .iter()
        .filter_map(V::as_str)
        .collect::<Vec<_>>()
        .join(" ");
    let parsed = web(link);
    let domain = v["domain"]
        .as_str()
        .or_else(|| parsed.as_ref()?.host_str())
        .unwrap_or_default();
    let marker = if star { "★ " } else { "" };
    row(title, bookmark_icon(domain), actions)
        .with_subtitle(format!("{marker}{domain}  {tags}"))
        .with_identity_key(format!("bookmark:{id}"))
        .with_preview(WoxPreview::markdown(preview))
}
fn legacy_key(_: &Host, f: &Fields) -> Option<String> {
    let kind = get(f, "kind");
    let id = if kind == "tag" {
        get(f, "tag")
    } else {
        get(f, "id")
    };
    Some(format!("{kind}:{id}"))
}
fn restore_item(h: &Host, db: &mut Store, key: &str) -> Option<QueryResult> {
    if key.starts_with("folder:") {
        return render(h, db, &Query::default(), "folders", "")
            .0
            .into_iter()
            .find(|r| r.identity_key == key);
    }
    let v = db.data["items"].get(key.strip_prefix("bookmark:")?)?;
    let mut opts = folders(&db.data);
    opts.insert(0, ("-1".into(), h.tr("unsorted")));
    Some(bookmark(h, v, &opts, &h.setting("defaultAction"), false))
}
fn render(
    h: &Host,
    db: &mut Store,
    q: &Query,
    cmd: &str,
    raw: &str,
) -> (Vec<QueryResult>, Vec<QueryRefinement>) {
    let mut opts = folders(&db.data);
    if cmd == "tags" {
        return (tag_rows(h, counts(&db.data), raw, "rd"), vec![]);
    }
    if cmd == "folders" {
        return (
            opts.into_iter()
                .filter(|(_, p)| p.to_lowercase().contains(&raw.to_lowercase()))
                .map(|(id, p)| {
                    row(
                        &p,
                        plugin_icon(),
                        vec![h
                            .go("view", format!("rd c:{id} "))
                            .with_icon(action_icon("folder"))],
                    )
                    .with_identity_key(format!("folder:{id}"))
                })
                .collect(),
            vec![],
        );
    }
    opts.insert(0, ("-1".into(), h.tr("unsorted")));
    let r = &q.refinements;
    if cmd == "save" || web(raw.split_whitespace().next().unwrap_or("")).is_some() {
        let mut v = save_input(raw, &q.env.active_browser_url);
        let default = h.setting("defaultSaveCollection");
        let cid = resolve(&opts, r.get("save_collection").unwrap_or(&default));
        let selected = cid.clone().unwrap_or_default();
        let mut actions = vec![];
        if let Some(id) = cid {
            v["collection"] = json!({"$id":id.parse::<i64>().unwrap()});
            if web(s(&v, "link")).is_some() {
                let body = v.clone();
                actions.push(h.action("save", move |h| mutate(h, "", body.clone()).map(drop)))
            }
        }
        actions.push(editor(h, &v, String::new(), &selected, &opts));
        let label = if selected.is_empty() {
            "invalid"
        } else {
            "save"
        };
        return (
            vec![row(&h.tr(label), plugin_icon(), actions).with_subtitle(s(&v, "link"))],
            vec![h.filter("save_collection", "collection", &selected, opts)],
        );
    }
    let (page, mut terms) = page_terms(raw);
    let last = h.setting("useLastCollection") == "true";
    let mut cid = match cmd {
        "trash" => -99,
        "unsorted" => -1,
        "recent" => 0,
        _ => get(r, "collection").parse().unwrap_or_else(|_| {
            if last {
                db.extra.last.parse().unwrap_or(0)
            } else {
                0
            }
        }),
    };
    terms.retain(|t| {
        if let Some(n) = t.strip_prefix("c:").and_then(|x| x.parse().ok()) {
            cid = n;
            false
        } else {
            true
        }
    });
    if !last {
        db.extra.last.clear()
    }
    if last && cmd.is_empty() && cid != -99 {
        db.extra.last = cid.to_string()
    }
    let results = search(&db.data, cid, get(r, "type"), get(r, "sort"), &terms);
    let default = h.setting("defaultAction");
    let trash = ("-99".to_string(), h.tr("trash"));
    if cid == -99 {
        opts.push(trash.clone())
    }
    let rows = paginate(h, q, &results, page, |v| {
        bookmark(h, v, &opts, &default, cid == -99)
    });
    if cid != -99 {
        opts.push(trash)
    }
    opts.insert(0, ("0".into(), h.tr("all_collections")));
    let kinds = [
        "all", "link", "article", "image", "video", "document", "audio",
    ]
    .map(|k| (k.into(), h.tr(&format!("type_{k}"))));
    let sorts = [
        ("auto", "auto"),
        ("-created", "newest"),
        ("created", "oldest"),
        ("title", "title_asc"),
        ("-title", "title_desc"),
        ("domain", "domain"),
    ]
    .map(|(k, l)| (k.into(), h.tr(&format!("sort_{l}"))));
    (
        rows,
        vec![
            h.filter("collection", "collection", &cid.to_string(), opts),
            h.filter("type", "ref_type", "all", kinds.into()),
            h.filter("sort", "sort", "auto", sorts.into()),
        ],
    )
}
fn summary(v: &V) -> V {
    json!({"id":v["_id"],"url":v["link"],"title":v["title"],"collection_id":col(v),"tags":v["tags"],"note":v["note"],"excerpt":v["excerpt"],"type":v["type"],"important":v["important"]})
}
fn tool(h: &Host, name: &str, mut args: V) -> PluginResult<V> {
    let id = args["id"].as_u64().unwrap_or_default();
    match name{
 "list_collections"|"list_tags"|"search_bookmarks"=>DB.with_borrow(|db|{
 let data=&db.data;if data.is_null(){return Err(h.tr("loading"))}
 if name=="list_collections"{return Ok(json!({"collections":folders(data).into_iter().map(|(id,path)|{let v=&data["folders"][id];json!({"id":v["_id"],"title":v["title"],"path":path,"count":v["count"]})}).collect::<Vec<_>>()}))}
 if name=="list_tags"{return Ok(json!({"tags":counts(data).into_iter().filter(|(k,_)|k.contains(s(&args,"keyword"))).map(|(k,n)|json!({"tag":k,"count":n})).collect::<Vec<_>>()}))}
 let mut terms=words(&s(&args,"keyword").to_lowercase());if let Some(t)=args["tag"].as_str(){terms.push(format!("#{}",t.to_lowercase()))}
 let rows=search(data,args["collection_id"].as_i64().unwrap_or(0),s(&args,"type"),s(&args,"sort"),&terms);
 let skip=(args["page"].as_u64().unwrap_or(1) as usize).saturating_sub(1).saturating_mul(35);
 Ok(json!({"items":rows.iter().skip(skip).take(35).map(|v|summary(v)).collect::<Vec<_>>(),"has_more":rows.len()>skip.saturating_add(35)}))
 }),
 "get_bookmark_details" if id>0=>Ok(json!({"bookmark":summary(&h.fetch(&format!("/raindrop/{id}"))?["item"])})),
 "delete_bookmark" if id>0=>{mutate(h,&id.to_string(),V::Null)?;Ok(json!({"deleted":true,"id":id}))}
 "save_bookmark"|"update_bookmark"=>{
 let save=name=="save_bookmark";
 if !save&&id==0{return Err(h.tr("invalid"))}
 let map=args.as_object_mut().unwrap();map.remove("id");
 if let Some(link)=map.remove("url"){map.insert("link".into(),link);}
 if let Some(cid)=map.remove("collection_id"){map.insert("collection".into(),json!({"$id":cid}));}
 else if save{
 let cid=DB.with_borrow(|db|resolve(&folders(&db.data),&h.setting("defaultSaveCollection"))).ok_or_else(||h.tr("invalid"))?;
 map.insert("collection".into(),json!({"$id":cid.parse::<i64>().unwrap()}));
 }
 let target=if save{String::new()}else{id.to_string()};
 let v=summary(&mutate(h,&target,args)?);
 Ok(if save{v}else{json!({"bookmark":v})})
 }
 _=>Err(h.tr("invalid"))
 }
}

#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn favicon_guard() {
        assert_eq!(
            bookmark_icon("Docs.Example.COM.").image_data,
            "https://rdl.ink/favicon/docs.example.com"
        );
        assert_eq!(
            bookmark_icon("bücher.example").image_data,
            "https://rdl.ink/favicon/xn--bcher-kva.example"
        );
        for host in [
            "",
            "localhost",
            "home.arpa",
            "printer.local",
            "x.INTERNAL.",
            "test.localhost",
            "nas.home.arpa",
            "127.0.0.1",
            "10.0.0.1",
            "::1",
            "[::1]",
            "127.1",
            "bad..test",
            "a.b:123",
            "local/a.b",
            "x.y@host.test",
            "-bad.example",
            "bad_label.test",
        ] {
            assert_eq!(
                bookmark_icon(host).image_type,
                WoxImageType::Base64,
                "{host}"
            );
        }
    }
    #[test]
    fn star_preserves_favicon() {
        let c = Context::new("test", "icons");
        let h = Host::new(&c, &WoxApi);
        let v = json!({"_id":1,"link":"https://example.org/page","important":true});
        let result = bookmark(&h, &v, &vec![], "open", false);
        assert_eq!(
            result.icon.image_data,
            "https://rdl.ink/favicon/example.org"
        );
        assert!(result.sub_title.starts_with('★'));
        assert!(result
            .actions
            .iter()
            .all(|a| a.icon.image_type == WoxImageType::Svg));
    }
    #[test]
    fn pagination_limits() {
        for (trash, cap) in [(false, 20), (true, 4)] {
            assert!(has_next_page(trash, cap - 1, 50, None));
            assert!(!has_next_page(trash, cap, 50, None));
            assert!(!has_next_page(trash, cap, 50, Some(100000)));
            assert!(!has_next_page(trash, 1, 49, None));
            assert!(!has_next_page(trash, 1, 50, Some(50)));
        }
    }
    #[test]
    fn trash_is_disjoint() {
        let mut data = V::Null;
        index(&mut data, &json!({"_id":4,"collection":{"$id":1}}), false);
        index(&mut data, &json!({"_id":4,"collection":{"$id":1}}), true);
        index(&mut data, &json!({"_id":5,"collection":{"$id":-99}}), false);
        assert!(search(&data, 0, "all", "auto", &[]).is_empty());
        assert_eq!(search(&data, -99, "all", "auto", &[]).len(), 2);
        index(&mut data, &json!({"_id":4,"collection":{"$id":2}}), false);
        assert_eq!(search(&data, 2, "all", "auto", &[]).len(), 1);
        assert_eq!(search(&data, -99, "all", "auto", &[]).len(), 1);
    }
    #[test]
    fn ranking() {
        let a = json!({"title":"Rust","note":"language","domain":"docs.rs","tags":["systems"]});
        let b = json!({"note":"Rust"});
        assert!(rank(&a, &words("rust")) > rank(&b, &words("rust")));
        assert!(rank(&a, &words("rst lng dcs #systems")).is_some());
        assert!(rank(&a, &words("-#systems")).is_none());
    }
    #[test]
    fn save_and_edit() {
        let v = save_input("A title #\"two words\" #x", "https://example.org");
        assert_eq!(v["tags"], json!(["two words", "x"]));
        assert_eq!(v["title"], "A title");
        let f = serde_json::from_value(
            json!({"link":v["link"],"collection":"123","tags":"x, y","note":"n"}),
        )
        .unwrap();
        let b = payload(&f).unwrap();
        assert_eq!(b["collection"]["$id"], 123);
        assert_eq!(b["tags"], json!(["x", "y"]));
        let opts = vec![("123".into(), "Parent / Child".into())];
        assert_eq!(resolve(&opts, "child").unwrap(), "123");
        assert_eq!(resolve(&opts, "-99"), None);
        assert_eq!(manifest()["Id"], "f7b51c3e-633a-4f4a-9842-f6c3a7fd94fa");
    }
}
