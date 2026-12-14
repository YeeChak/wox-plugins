include!("../../common.rs");
use std::collections::VecDeque;

fn credentials(c: &Context, a: &WoxApi) -> (String, String) {
    let raw = a.get_setting(c, "serverUrl");
    (
        server_url(&raw).unwrap_or_default(),
        a.get_setting(c, "accessToken").trim().to_string(),
    )
}
fn server_url(raw: &str) -> Option<String> {
    web(raw.trim())
        .filter(|u| {
            u.scheme() == "https"
                || matches!(u.host_str(), Some("localhost" | "127.0.0.1" | "[::1]"))
        })
        .filter(|u| u.query().is_none() && u.fragment().is_none())
        .map(|u| u.as_str().trim_end_matches('/').to_owned())
}
impl Host<'_> {
    fn options(&self, keys: &[&str]) -> Options {
        keys.iter().map(|k| (k.to_string(), self.tr(k))).collect()
    }
}
fn permission(h: &Host, actions: &mut Vec<QueryResultAction>) {
    actions.push(
        h.action("access", |h| {
            let u = web(&h.base).ok_or_else(|| h.tr("config"))?;
            let host = &u[url::Position::BeforeHost..url::Position::AfterPort];
            let r = h.a.request_network_permission(
                h.c,
                NetworkPermissionRequestOption::new(vec![host.to_owned()]),
            );
            if !r.success {
                return Err(h.tr("error"));
            }
            h.schedule("manual");
            Ok(())
        })
        .with_prevent_hide(true),
    )
}
fn valid(id: &str) -> bool {
    !id.is_empty()
        && id
            .bytes()
            .all(|b| b.is_ascii_alphanumeric() || matches!(b, b'_' | b'-'))
}
fn uid(v: &V) -> &str {
    let name = s(v, "name");
    if !s(v, "uid").is_empty() {
        s(v, "uid")
    } else {
        name.strip_prefix("memos/").unwrap_or(name)
    }
}
fn archived(v: &V) -> bool {
    v["state"] == "ARCHIVED" || v["rowStatus"] == "ARCHIVED"
}
fn tags(v: &V) -> Vec<&str> {
    let mut tags: Vec<_> = list(&v["tags"]).iter().filter_map(V::as_str).collect();
    if tags.is_empty() {
        tags.extend(
            s(v, "content")
                .split_whitespace()
                .filter_map(|t| t.strip_prefix('#'))
                .filter(|t| !t.is_empty()),
        )
    }
    tags.sort_unstable();
    tags.dedup();
    tags
}
struct SyncJob {
    data: V,
    full: bool,
    archive: bool,
    token: String,
    seen: HashSet<String>,
}
impl SyncJob {
    fn start(old: &V, full: bool) -> Self {
        Self {
            data: if full {
                json!({"items":{},"prefix":old["prefix"]})
            } else {
                old.clone()
            },
            full,
            archive: false,
            token: String::new(),
            seen: HashSet::new(),
        }
    }
    fn step(&mut self, h: &Host, old: &V) -> PluginResult<bool> {
        let state = if self.archive { "ARCHIVED" } else { "NORMAL" };
        let mut params = url::form_urlencoded::Serializer::new(String::new());
        params
            .append_pair("pageSize", "100")
            .append_pair("state", state)
            .append_pair("orderBy", "update_time desc");
        if !self.token.is_empty() {
            params.append_pair("pageToken", &self.token);
        }
        let path = format!("/memos?{}", params.finish());
        let mut prefix = s(&self.data, "prefix").to_owned();
        let result = if prefix.is_empty() {
            prefix = "/api".into();
            match h.fetch(&format!("{prefix}{path}")) {
                Err(e)
                    if ["(HTTP 404)", "(HTTP 405)", "(HTTP 200)"]
                        .iter()
                        .any(|code| e.ends_with(code)) =>
                {
                    prefix = "/api/v1".into();
                    h.fetch(&format!("{prefix}{path}"))?
                }
                r => r?,
            }
        } else {
            h.fetch(&format!("{prefix}{path}"))?
        };
        if !result.is_object() || (!result["memos"].is_null() && !result["memos"].is_array()) {
            return Err(h.tr("error"));
        }
        self.data["prefix"] = json!(prefix);
        let mut known = false;
        for memo in list(&result["memos"]) {
            let fallback = memo["id"]
                .as_u64()
                .map(|n| n.to_string())
                .unwrap_or_default();
            let id = if uid(memo).is_empty() {
                fallback.as_str()
            } else {
                uid(memo)
            };
            if valid(id) {
                known |= old["items"][id] == *memo && memo["pinned"] != true;
                self.data["items"][id] = memo.clone();
                if uid(memo).is_empty() {
                    self.data["items"][id]["uid"] = json!(id)
                }
            }
        }
        self.token = s(&result, "nextPageToken").to_owned();
        if !self.token.is_empty() && (self.full || !known) {
            if !self.seen.insert(self.token.clone()) {
                return Err(h.tr("error"));
            }
            return Ok(false);
        }
        self.token.clear();
        self.seen.clear();
        let done = self.archive;
        self.archive = true;
        Ok(done)
    }
}
#[derive(Default)]
struct Extra {
    // RefreshQuery reruns the same search. Never requeue an evicted image until
    // the visible result set changes, even when it exceeds the memory budget.
    visible: Vec<String>,
    attempted: HashSet<String>,
    queue: VecDeque<String>,
    cache: VecDeque<(String, String)>,
}
impl Extra {
    fn begin(&mut self, visible: Vec<String>) {
        if self.visible != visible {
            self.visible = visible;
            self.queue.clear();
            self.attempted.clear();
        }
    }
    fn enqueue(&mut self, url: String) -> bool {
        if self.queue.len() >= 8 || !self.attempted.insert(url.clone()) {
            return false;
        }
        self.queue.push_back(url);
        self.queue.len() == 1
    }
}
fn image_request(base: &str, raw: &str, token: &str) -> Option<HttpFetchOption> {
    let url = web(raw)?;
    if url.origin() != web(base)?.origin() {
        return None;
    }
    Some(
        HttpFetchOption::new(url.as_str())
            .header("Authorization", format!("Bearer {token}"))
            .header("Cookie", format!("memos.access-token={token}"))
            .follow_redirects(false)
            .timeout_ms(8000)
            .response_binary(true)
            .max_response_bytes(8 << 20),
    )
}
fn images(h: &Host, db: &mut Store) {
    let x = &mut db.extra;
    if h.setting("imagePreview") == "false" {
        *x = Extra::default();
        return;
    }
    let Some(url) = x.queue.pop_front() else {
        return;
    };
    if let Some(req) = image_request(&h.base, &url, &h.token) {
        let r = h.a.http_fetch(h.c, req);
        let b = r.body_base64;
        let mime = if b.starts_with("iVBORw0KGgo") {
            "png"
        } else if b.starts_with("/9j/") {
            "jpeg"
        } else if b.starts_with("R0lGOD") {
            "gif"
        } else if b.starts_with("UklGR") && b.get(11..16) == Some("XRUJQ") {
            "webp"
        } else {
            ""
        };
        let data = if r.status_code == 200
            && b.len() <= (8usize << 20).div_ceil(3) * 4
            && !mime.is_empty()
        {
            format!("data:image/{mime};base64,{b}")
        } else {
            String::new()
        };
        while x.cache.len() >= 24
            || x.cache.iter().map(|p| p.1.len()).sum::<usize>() + data.len() > 32 << 20
        {
            x.cache.pop_front();
        }
        x.cache.push_back((url, data));
        h.refresh()
    }
    if !x.queue.is_empty() {
        h.schedule("image")
    }
}
fn attachment(base: &str, a: &V) -> Option<String> {
    let filename = s(a, "filename");
    if !["type", "mimeType", "mime_type"]
        .iter()
        .any(|k| s(a, k).trim().to_ascii_lowercase().starts_with("image/"))
        && !["png", "jpg", "jpeg", "gif", "webp"]
            .contains(&filename.rsplit('.').next()?.to_lowercase().as_str())
    {
        return None;
    }
    if let Some(link) = ["externalLink", "external_link"]
        .iter()
        .map(|k| s(a, k).trim())
        .find(|link| !link.is_empty())
    {
        return web(link).map(String::from);
    }
    let name = s(a, "name").trim_start_matches('/');
    if !name.split('/').all(valid) {
        return None;
    }
    let mut u = web(base)?;
    u.path_segments_mut()
        .ok()?
        .pop_if_empty()
        .push("file")
        .extend(name.split('/'))
        .push(filename);
    Some(u.into())
}
fn preview(h: &Host, x: &mut Extra, v: &V, enabled: bool) -> WoxPreview {
    let mut md = s(v, "content").to_string();
    if enabled {
        for a in list(&v["attachments"])
            .iter()
            .chain(list(&v["resources"]))
            .take(4)
        {
            let Some(url) = attachment(&h.base, a) else {
                continue;
            };
            let Some(target) = web(&url) else { continue };
            if web(&h.base).is_none_or(|base| base.origin() != target.origin()) {
                // External images are rendered by Wox without plugin credentials.
                let src = target.as_str().replace('(', "%28").replace(')', "%29");
                md.push_str(&format!("\n\n![]({src})"));
            } else if let Some((_, data)) = x.cache.iter().find(|p| p.0 == url) {
                if !data.is_empty() {
                    md.push_str(&format!("\n\n![]({data})"))
                }
            } else if x.enqueue(url) {
                h.schedule("image")
            }
        }
    }
    WoxPreview::markdown(md)
}
fn payload(id: &str, mut body: V) -> Option<(String, String, V)> {
    if id.is_empty() {
        return (!s(&body, "content").trim().is_empty())
            .then(|| ("POST".into(), "/memos".into(), body));
    }
    if !valid(id) {
        return None;
    }
    let name = format!("memos/{id}");
    if body.is_null() {
        return Some(("DELETE".into(), format!("/{name}"), body));
    }
    let mask = body
        .as_object()?
        .keys()
        .cloned()
        .collect::<Vec<_>>()
        .join(",");
    if mask.is_empty() {
        return None;
    }
    body["name"] = json!(name);
    Some(("PATCH".into(), format!("/{name}?updateMask={mask}"), body))
}
fn api(h: &Host) -> PluginResult<String> {
    let p = DB.with_borrow(|db| s(&db.data, "prefix").to_owned());
    if !p.is_empty() {
        return Ok(p);
    }
    let mut job = SyncJob::start(&V::Null, true);
    job.step(h, &V::Null)?;
    Ok(s(&job.data, "prefix").into())
}
fn mutate(h: &Host, id: &str, body: V) -> PluginResult<V> {
    let (method, path, body) = payload(id, body).ok_or_else(|| h.tr("invalid"))?;
    let v = h.request(&format!("{}{path}", api(h)?), &method, &body)?;
    DB.with_borrow_mut(|db| {
        if method == "DELETE" {
            if let Some(m) = db.data["items"].as_object_mut() {
                m.remove(id);
            }
        } else if valid(uid(&v)) {
            db.data["items"][uid(&v)] = v.clone()
        }
    });
    h.changed();
    Ok(json!({"memo":v,"deleted":method=="DELETE"}))
}
fn default_content(raw: &str, defaults: &str) -> String {
    let mut body = raw.trim().to_owned();
    if !body.is_empty() {
        for t in defaults.split_whitespace() {
            let tag = format!("#{}", t.trim_start_matches('#'));
            if !body.split_whitespace().any(|w| w == tag) {
                body.push(' ');
                body.push_str(&tag)
            }
        }
    }
    body
}
fn editor(h: &Host, id: String, body: &str, vis: &str) -> QueryResultAction {
    let fields = vec![
        h.field("content", body, 12),
        h.select(
            "visibility",
            vis,
            &h.options(&["PRIVATE", "PROTECTED", "PUBLIC"]),
        ),
    ];
    h.form(
        if id.is_empty() { "create" } else { "edit" },
        fields,
        move |h, f| {
            let text = get(f, "content").trim();
            if text.is_empty() {
                return Err(h.tr("invalid"));
            }
            let content = if id.is_empty() {
                default_content(text, &h.setting("defaultTags"))
            } else {
                text.to_owned()
            };
            mutate(
                h,
                &id,
                json!({"content":content,"visibility":get(f,"visibility")}),
            )
            .map(drop)
        },
    )
}
fn rank(v: &V, terms: &[String]) -> Option<i64> {
    let text = s(v, "content").to_lowercase();
    let mut score = if v["pinned"] == true { 20 } else { 0 };
    for t in terms {
        let term = t.trim_start_matches('-');
        let hit = if let Some(tag) = term.strip_prefix('#') {
            tags(v).iter().any(|x| x.to_lowercase() == tag)
        } else {
            text.contains(term)
        };
        if hit == t.starts_with('-') {
            return None;
        }
        if text.starts_with(term) {
            score += 10
        }
    }
    Some(score)
}
fn legacy_key(h: &Host, f: &Fields) -> Option<String> {
    let account = format!("{:x}", Sha256::digest(format!("{}|{}", h.base, h.token)));
    (get(f, "account") == &account[..16]).then(|| format!("memo:{}", get(f, "uid")))
}
fn restore_item(h: &Host, db: &mut Store, key: &str) -> Option<QueryResult> {
    let memo = db.data["items"].get(key.strip_prefix("memo:")?)?;
    Some(memo_row(
        h,
        &mut db.extra,
        memo,
        h.setting("imagePreview") != "false",
        h.setting("defaultAction") == "copy",
    ))
}
fn memo_row(h: &Host, extra: &mut Extra, v: &V, enabled: bool, copy: bool) -> QueryResult {
    let id = uid(v).to_owned();
    let text = s(v, "content");
    let url = format!("{}/memos/{id}", h.base);
    let mut actions = vec![
        h.open(url.clone()),
        h.copy("action_copy", text.into()),
        h.copy("copy_link", url),
        editor(h, id.clone(), text, s(v, "visibility")).with_hotkey("ctrl+e"),
    ];
    if copy {
        actions[0].hotkey = "ctrl+o".into();
        actions.swap(0, 1)
    }
    let target = id.clone();
    actions.push(
        h.form("append", vec![h.field("append", "", 8)], move |h, f| {
            let more = get(f, "append").trim();
            if more.is_empty() {
                return Err(h.tr("invalid"));
            }
            let live = h.fetch(&format!("{}/memos/{target}", api(h)?))?;
            let old = live["content"].as_str().ok_or_else(|| h.tr("error"))?;
            mutate(h, &target, json!({"content":format!("{old}\n{more}")})).map(drop)
        }),
    );
    let pinned = v["pinned"] == true;
    let archive = archived(v);
    for (key, body) in [
        (
            if pinned { "unpin" } else { "pin" },
            json!({"pinned":!pinned}),
        ),
        (
            if archive { "restore" } else { "archive" },
            json!({"state":if archive{"NORMAL"}else{"ARCHIVED"}}),
        ),
    ] {
        let target = id.clone();
        actions.push(h.action(key, move |h| mutate(h, &target, body.clone()).map(drop)))
    }
    actions.push(h.remove(id.clone()));
    row(
        text.trim().lines().next().unwrap_or(&id),
        if archive {
            icon("rows", "archived")
        } else if pinned {
            icon("rows", "pinned")
        } else {
            plugin_icon()
        },
        actions,
    )
    .with_identity_key(format!("memo:{id}"))
    .with_subtitle(format!("{}  {}", s(v, "updateTime"), tags(v).join(" ")))
    .with_preview(preview(h, extra, v, enabled))
}
fn visibility(setting: &str) -> &str {
    match setting.trim() {
        "PUBLIC" => "PUBLIC",
        "PROTECTED" => "PROTECTED",
        _ => "PRIVATE",
    }
}
fn render(
    h: &Host,
    db: &mut Store,
    q: &Query,
    cmd: &str,
    raw: &str,
) -> (Vec<QueryResult>, Vec<QueryRefinement>) {
    let create = cmd == "new" || raw.starts_with(['+', '!']);
    let mut rows = vec![];
    if create || (cmd.is_empty() && !raw.is_empty()) {
        let text = if cmd == "new" {
            raw
        } else {
            raw.trim_start_matches(['+', '!']).trim()
        };
        let setting = h.setting("defaultVisibility");
        let vis = visibility(&setting);
        let mut actions = Vec::new();
        let form = editor(h, String::new(), text, vis).with_icon(action_icon("edit"));
        if create && !text.trim().is_empty() {
            let content = default_content(text, &h.setting("defaultTags"));
            let body = json!({"content":content,"visibility":vis});
            actions.push(h.action("create", move |h| {
                mutate(h, "", body.clone())?;
                h.toast(&h.tr("done"));
                Ok(())
            }));
            actions.push(form.with_hotkey("ctrl+e"));
        } else {
            actions.push(form);
        }
        rows.push(row(&h.tr("create"), plugin_icon(), actions).with_subtitle(text));
        if create {
            return (rows, vec![]);
        }
    }
    let items = db.data["items"]
        .as_object()
        .into_iter()
        .flat_map(|m| m.values())
        .filter(|v| archived(v) == (cmd == "archive"));
    if cmd == "tags" {
        let mut counts = BTreeMap::new();
        for v in items {
            for t in tags(v) {
                *counts.entry(t.into()).or_default() += 1
            }
        }
        return (tag_rows(h, counts, raw, "mm"), vec![]);
    }
    let r = &q.refinements;
    let vis = get(r, "visibility");
    let sort = get(r, "sort");
    let (page, terms) = page_terms(raw);
    let mut matches: Vec<_> = items
        .filter(|v| {
            (matches!(vis, "" | "all") || v["visibility"] == vis)
                && (get(r, "pin") != "pinned" || v["pinned"] == true)
        })
        .filter_map(|v| rank(v, &terms).map(|score| (v, score)))
        .collect();
    matches.sort_by_cached_key(|(v, n)| {
        std::cmp::Reverse((
            if matches!(sort, "updated" | "created") {
                0
            } else {
                *n
            },
            s(
                v,
                if sort == "created" {
                    "createTime"
                } else {
                    "updateTime"
                },
            )
            .to_owned(),
        ))
    });
    let copy = h.setting("defaultAction") == "copy";
    let enabled = h.setting("imagePreview") != "false";
    if enabled {
        db.extra.begin(
            matches
                .iter()
                .skip(page.saturating_mul(40))
                .take(40)
                .map(|(v, _)| format!("{}:{}", uid(v), s(v, "updateTime")))
                .collect(),
        );
    } else {
        db.extra = Extra::default()
    }
    let mut results = paginate(h, q, &matches, page, |(v, _)| {
        memo_row(h, &mut db.extra, v, enabled, copy)
    });
    results.append(&mut rows);
    (
        results,
        vec![
            h.filter(
                "visibility",
                "visibility",
                "all",
                h.options(&["all", "PRIVATE", "PROTECTED", "PUBLIC"]),
            ),
            h.filter(
                "pin",
                "pin",
                "all",
                vec![("all".into(), h.tr("all")), ("pinned".into(), h.tr("pin"))],
            ),
            h.filter(
                "sort",
                "sort",
                "auto",
                h.options(&["auto", "created", "updated"]),
            ),
        ],
    )
}
fn tool(h: &Host, name: &str, mut args: V) -> PluginResult<V> {
    let id = s(&args, "id").to_owned();
    match name {
        "search_memos" => {
            let mut terms = words(&s(&args, "keyword").to_lowercase());
            if let Some(tag) = args["tag"].as_str() {
                terms.push(format!("#{}", tag.to_lowercase()))
            }
            DB.with_borrow(|db|{if db.data.is_null(){return Err(h.tr("loading"))}
 Ok(json!({"items":db.data["items"].as_object().into_iter().flat_map(|m|m.values()).filter(|v|!archived(v)&&rank(v,&terms).is_some()&&(args["pinned"].is_null()||args["pinned"]==v["pinned"])).take(40).collect::<Vec<_>>()}))})
        }
        "create_memo" => {
            if s(&args, "visibility").trim().is_empty() {
                args["visibility"] = json!(visibility(&h.setting("defaultVisibility")))
            }
            mutate(h, "", args)
        }
        "update_memo" if valid(&id) => {
            args.as_object_mut().unwrap().remove("id");
            mutate(h, &id, args)
        }
        "delete_memo" if valid(&id) => mutate(h, &id, V::Null),
        _ => Err(h.tr("invalid")),
    }
}

#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn refreshed_query_does_not_loop_on_eviction() {
        let mut x = Extra::default();
        x.begin(vec!["a".into()]);
        assert!(x.enqueue("url".into()));
        x.queue.pop_front();
        x.begin(vec!["a".into()]);
        assert!(!x.enqueue("url".into()));
        assert!(x.queue.is_empty());
        x.begin(vec!["b".into()]);
        assert!(x.enqueue("url".into()));
    }
    #[test]
    fn permission_action_is_default_only_when_denied() {
        let c = Context::new("test", "access");
        let h = Host::new(&c, &WoxApi);
        for name in ["sync", "access"] {
            h.labels.borrow_mut().insert(name.into(), name.into());
        }
        for (denied, expected) in [(true, "access"), (false, "sync")] {
            let result = row("sync", icon("rows", "sync"), sync_actions(&h, denied));
            let defaults: Vec<_> = result
                .actions
                .iter()
                .filter(|a| a.is_default)
                .map(|a| a.name.as_str())
                .collect();
            assert_eq!(defaults, [expected]);
        }
    }
    #[test]
    fn memo_icons() {
        let c = Context::new("test", "icons");
        let h = Host::new(&c, &WoxApi);
        for (state, pinned, key) in [
            ("NORMAL", false, "memo"),
            ("NORMAL", true, "pinned"),
            ("ARCHIVED", true, "archived"),
        ] {
            let v = json!({"name":"memos/abc","state":state,"pinned":pinned,"content":"memo"});
            let result = memo_row(&h, &mut Extra::default(), &v, false, false);
            assert_eq!(result.icon.image_data, icon("rows", key).image_data);
            assert!(result
                .actions
                .iter()
                .all(|a| a.icon.image_type == WoxImageType::Svg));
        }
        for name in ["tag", "sync", "archived", "pinned"] {
            assert_eq!(icon("rows", name).image_type, WoxImageType::Svg);
        }
    }
    #[test]
    fn server_transport() {
        for denied in [
            "http://example.com",
            "http://localhost.example.org",
            "http://127.0.0.2",
            "http://[::2]",
            "http://localhost@evil.test",
        ] {
            assert!(server_url(denied).is_none(), "{denied}");
        }
        for allowed in [
            "http://localhost",
            "http://127.0.0.1:5230",
            "http://[::1]:5230",
            "https://memos.example.com",
        ] {
            assert_eq!(server_url(allowed).as_deref(), Some(allowed));
        }
    }
    #[test]
    fn external_preview_has_no_authenticated_download() {
        let c = Context::new("test", "images");
        let mut h = Host::new(&c, &WoxApi);
        h.base = "https://memo.example".into();
        h.token = "secret".into();
        let v = json!({"attachments":[
            {"mimeType":"image/jpeg","externalLink":"https://cdn.example/a.jpg"},
            {"mime_type":"image/png","external_link":"http://cdn.example/a(b).png"},
            {"type":"image/png","externalLink":"javascript:bad"},
            {"type":"image/png","external_link":"https://memo.example/private"}
        ]});
        let mut x = Extra::default();
        let md = preview(&h, &mut x, &v, true).preview_data;
        assert!(md.contains("![](https://cdn.example/a.jpg)"));
        assert!(md.contains("![](http://cdn.example/a%28b%29.png)"));
        assert!(!md.contains("javascript:") && !md.contains("private") && !md.contains("secret"));
        assert_eq!(
            x.queue.into_iter().collect::<Vec<_>>(),
            ["https://memo.example/private"]
        );
        assert!(image_request(&h.base, "https://cdn.example/a.jpg", &h.token).is_none());
    }
    #[test]
    fn capture_defaults() {
        assert_eq!(visibility(" "), "PRIVATE");
        assert_eq!(visibility("PUBLIC"), "PUBLIC");
        let c = Context::new("test", "capture");
        let h = Host::new(&c, &WoxApi);
        for (cmd, text, quick) in [
            ("", "+ hello", true),
            ("new", "hello", true),
            ("new", "", false),
            ("", "+", false),
        ] {
            let rows = render(&h, &mut Store::default(), &Query::default(), cmd, text).0;
            let actions = &rows[0].actions;
            assert!(actions[0].is_default);
            assert_eq!(actions[0].form.is_empty(), quick);
            assert_eq!(actions.len(), if quick { 2 } else { 1 });
            assert!(!actions.last().unwrap().form.is_empty());
        }
    }
    #[test]
    fn origin_guard() {
        let base = "https://m.example:443/sub";
        for bad in [
            "http://m.example/x",
            "https://m.example.evil/x",
            "https://m.example:444/x",
            "https://m.example@evil.test/x",
            "file:///x",
            "//evil.test",
            "javascript:alert(1)",
        ] {
            assert!(image_request(base, bad, "secret").is_none(), "{bad}");
        }
        let req = image_request(base, "https://M.example/file/x", "secret").unwrap();
        assert_eq!(req.headers["Authorization"], "Bearer secret");
        assert_eq!(req.headers["Cookie"], "memos.access-token=secret");
        assert_eq!(req.follow_redirects, Some(false));
        assert_eq!(req.max_response_bytes, 8 << 20);
        assert_eq!(
            attachment(base, &json!({"filename":"a b.png","name":"attachments/a"})).unwrap(),
            "https://m.example/sub/file/attachments/a/a%20b.png"
        );
    }
    #[test]
    fn ranking_and_tags() {
        let a = json!({"content":"Rust #dev","pinned":true});
        let b = json!({"content":"Rust #dev"});
        let t = words("rust #dev -#other");
        assert!(rank(&a, &t) > rank(&b, &t));
        assert_eq!(rank(&a, &words("-#dev")), None);
        assert_eq!(default_content("x #dev", "dev rust"), "x #dev #rust");
    }
    #[test]
    fn patches() {
        assert!(payload("../id", V::Null).is_none());
        assert!(payload("", json!({"content":" "})).is_none());
        let (m, p, b) = payload("m_1", json!({"pinned":true})).unwrap();
        assert_eq!(
            (m.as_str(), p.as_str()),
            ("PATCH", "/memos/m_1?updateMask=pinned")
        );
        assert_eq!(b, json!({"name":"memos/m_1","pinned":true}));
        assert_eq!(manifest()["Id"], "7c3e9a14-5b2d-4f86-9e41-2d8c6a1f3b70");
    }
}
