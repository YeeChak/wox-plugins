use serde_json::{json, Value as V};
use sha2::{Digest, Sha256};
use std::{
    cell::RefCell,
    collections::{BTreeMap, HashMap, HashSet},
};
use url::Url;
use wox_plugin::*;

type Fields = HashMap<String, String>;
type Options = Vec<(String, String)>;
fn s<'a>(v: &'a V, k: &str) -> &'a str {
    v[k].as_str().unwrap_or_default()
}
fn list(v: &V) -> &[V] {
    v.as_array().map(Vec::as_slice).unwrap_or_default()
}
fn get<'a>(f: &'a Fields, k: &str) -> &'a str {
    f.get(k).map_or("", String::as_str)
}
fn web(raw: &str) -> Option<Url> {
    Url::parse(raw).ok().filter(|u| {
        matches!(u.scheme(), "http" | "https")
            && u.has_host()
            && u.username().is_empty()
            && u.password().is_none()
    })
}
fn words(raw: &str) -> Vec<String> {
    let mut quoted = false;
    raw.split(|c: char| {
        if c == '"' {
            quoted = !quoted
        }
        !quoted && c.is_whitespace()
    })
    .filter(|x| !x.is_empty())
    .map(|x| x.replace('"', ""))
    .collect()
}
fn command(q: &Query) -> (&str, &str) {
    let raw = q
        .query_hint
        .as_ref()
        .and_then(|hint| {
            hint.elements
                .iter()
                .rev()
                .find(|e| e.kind == "argument" && !e.value.is_empty())
        })
        .map_or(q.search.as_str(), |e| e.value.as_str())
        .trim();
    let (first, rest) = raw.split_once(char::is_whitespace).unwrap_or((raw, ""));
    for cmd in list(&manifest()["Commands"]) {
        let matches = |x: &str| {
            x.eq_ignore_ascii_case(s(cmd, "Command"))
                || list(&cmd["Aliases"]).iter().any(|a| a == x)
        };
        if matches(&q.command) {
            return (s(cmd, "Command"), raw);
        }
        if q.command.is_empty() && matches(first) {
            return (s(cmd, "Command"), rest.trim());
        }
    }
    ("", raw)
}
fn manifest() -> &'static V {
    static META: std::sync::OnceLock<V> = std::sync::OnceLock::new();
    META.get_or_init(|| {
        serde_json::from_str(include_str!(concat!(
            env!("CARGO_MANIFEST_DIR"),
            "/plugin.json"
        )))
        .unwrap()
    })
}
// SDK 0.1.3 exposes Base64 as an image type without a constructor.
fn plugin_icon() -> WoxImage {
    let data = s(manifest(), "Icon")
        .strip_prefix("base64:")
        .expect("base64 manifest icon");
    WoxImage {
        image_type: WoxImageType::Base64,
        image_data: data.to_owned(),
    }
}
// SVG assets are embedded from the corresponding single-file plugin.
fn icon(group: &str, key: &str) -> WoxImage {
    static ICONS: std::sync::OnceLock<V> = std::sync::OnceLock::new();
    let assets = ICONS.get_or_init(|| {
        serde_json::from_str(include_str!(concat!(
            env!("CARGO_MANIFEST_DIR"),
            "/src/icons.json"
        )))
        .unwrap()
    });
    assets[group][key]
        .as_str()
        .map(WoxImage::svg)
        .unwrap_or_else(plugin_icon)
}
fn action_icon(key: &str) -> WoxImage {
    let name = match key {
        "action_open" => "open",
        "action_copy" | "action_copy_url" | "action_copy_md" | "action_copy_title"
        | "copy_link" | "tags" => "copy",
        "create" | "append" | "save" => "add",
        "details" => "edit",
        "sync" | "access" => "execute",
        "view" | "next" => "search",
        "favorite" | "unfavorite" => "star",
        "unpin" => "pin",
        "restore" => "archive",
        other => other,
    };
    icon("actions", name)
}
#[derive(Default)]
struct Store {
    owner: String,
    data: V,
    error: String,
    permission_denied: bool,
    elapsed: u64,
    pending: Option<SyncJob>,
    extra: Extra,
}
thread_local! {static DB:RefCell<Store>=RefCell::default();}
struct Host<'a> {
    c: &'a Context,
    a: &'a WoxApi,
    base: String,
    token: String,
    owner: String,
    labels: RefCell<Fields>,
    permission_denied: std::cell::Cell<bool>,
}
impl<'a> Host<'a> {
    fn new(c: &'a Context, a: &'a WoxApi) -> Self {
        let (base, token) = credentials(c, a);
        let owner = format!("{:x}", Sha256::digest(format!("{base}\0{token}")));
        Self {
            c,
            a,
            base,
            token,
            owner,
            labels: RefCell::default(),
            permission_denied: std::cell::Cell::new(false),
        }
    }
    fn setting(&self, k: &str) -> String {
        self.a.get_setting(self.c, k)
    }
    fn tr(&self, k: &str) -> String {
        self.labels
            .borrow_mut()
            .entry(k.into())
            .or_insert_with(|| self.a.get_translation(self.c, k))
            .clone()
    }
    fn interval(&self) -> u64 {
        self.setting("syncIntervalSec")
            .parse::<u64>()
            .unwrap_or(60)
            .clamp(15, 3600)
    }
    fn schedule(&self, name: &str) {
        self.a.create_alarm(
            self.c,
            CreateAlarmOption::after(name, 100).persist_across_sessions(false),
        );
    }
    fn refresh(&self) {
        self.a.refresh_query(
            self.c,
            RefreshQueryParam::default().preserve_selected_index(true),
        )
    }
    fn restore(&self) {
        DB.with_borrow_mut(|db| {
            if db.owner != self.owner {
                let mut data = V::Null;
                if self.setting("diskCache") == "true" {
                    data = self.read_index().unwrap_or_default();
                }
                *db = Store {
                    owner: self.owner.clone(),
                    data,
                    ..Default::default()
                };
                self.schedule("startup");
            }
        })
    }
    // Wox limits each cache entry to 4 MiB. Publish the new slot only after
    // all UTF-8 chunks have been written, retaining the last good snapshot on failure.
    fn cache_meta(&self) -> Option<(u8, usize)> {
        let meta = self.a.read_cache(self.c, ReadCacheOption::new(&self.owner));
        serde_json::from_str::<(u8, usize)>(&meta.data)
            .ok()
            .filter(|(slot, n)| *slot < 2 && *n <= 256)
    }
    fn read_index(&self) -> Option<V> {
        let (slot, count) = self.cache_meta()?;
        let mut raw = String::new();
        for i in 0..count {
            let part = self.a.read_cache(
                self.c,
                ReadCacheOption::new(format!("{}-{slot}-{i}", self.owner)),
            );
            if !part.success || !part.found {
                return None;
            }
            raw.push_str(&part.data)
        }
        serde_json::from_str(&raw).ok()
    }
    fn persist(&self, db: &Store) {
        if self.setting("diskCache") != "true" {
            return;
        }
        let (prev, old_count) = self.cache_meta().unwrap_or_default();
        let slot = 1 - prev;
        let raw = db.data.to_string();
        let mut rest = raw.as_str();
        let mut i = 0;
        while !rest.is_empty() {
            let end = rest.floor_char_boundary(rest.len().min(3 << 20));
            let (part, tail) = rest.split_at(end);
            if i >= 256
                || !self
                    .a
                    .write_cache(
                        self.c,
                        WriteCacheOption::new(format!("{}-{slot}-{i}", self.owner), part),
                    )
                    .success
            {
                return self.toast(&self.tr("cache_error"));
            }
            i += 1;
            rest = tail;
        }
        if !self
            .a
            .write_cache(
                self.c,
                WriteCacheOption::new(&self.owner, json!([slot, i]).to_string()),
            )
            .success
        {
            return self.toast(&self.tr("cache_error"));
        }
        for j in 0..old_count {
            self.a.delete_cache(
                self.c,
                DeleteCacheOption::new(format!("{}-{prev}-{j}", self.owner)),
            );
        }
    }
    fn toast(&self, msg: &str) {
        self.a.show_toast_msg(self.c, ShowToastMsgOption::new(msg));
    }
    fn request(&self, path: &str, method: &str, body: &V) -> PluginResult<V> {
        let mut opt = HttpFetchOption::new(format!("{}{path}", self.base))
            .method(method)
            .follow_redirects(false)
            .timeout_ms(12000)
            .max_response_bytes(16 << 20)
            .header("Authorization", format!("Bearer {}", self.token));
        if !body.is_null() {
            opt = opt
                .header("Content-Type", "application/json")
                .body(body.to_string())
        }
        self.response(self.a.http_fetch(self.c, opt))
    }
    fn response(&self, r: HttpFetchResult) -> PluginResult<V> {
        self.permission_denied
            .set(r.err_code == HttpFetchErrorCode::PermissionDenied);
        if r.status_code == 0 {
            let mut detail = format!("{} ({:?})", self.tr("error"), r.err_code);
            for part in [r.blocked_host.trim(), r.err_msg.trim()] {
                if !part.is_empty() {
                    detail.push_str(" · ");
                    detail.push_str(part);
                }
            }
            return Err(detail);
        }
        if (200..300).contains(&r.status_code) {
            if r.body.trim().is_empty() {
                return Ok(V::Null);
            }
            if let Ok(v) = serde_json::from_str::<V>(&r.body) {
                if v["result"] != false {
                    return Ok(v);
                }
            }
        }
        Err(format!("{} (HTTP {})", self.tr("error"), r.status_code))
    }
    fn fetch(&self, path: &str) -> PluginResult<V> {
        self.request(path, "GET", &V::Null)
    }
    fn action(
        &self,
        key: &str,
        f: impl Fn(&Host) -> PluginResult<()> + Send + Sync + 'static,
    ) -> QueryResultAction {
        let owner = self.owner.clone();
        self.a
            .action(self.c, self.tr(key), move |c, a, _| {
                let h = Host::new(c, a);
                if h.owner != owner {
                    h.toast(&h.tr("config"));
                    return;
                }
                if let Err(e) = f(&h) {
                    h.toast(&e)
                }
            })
            .with_icon(action_icon(key))
    }
    fn form(
        &self,
        key: &str,
        fields: Vec<V>,
        f: impl Fn(&Host, &Fields) -> PluginResult<()> + Send + Sync + 'static,
    ) -> QueryResultAction {
        let owner = self.owner.clone();
        self.a
            .form_action(self.c, self.tr(key), move |c, a, x| {
                let h = Host::new(c, a);
                if h.owner != owner {
                    h.toast(&h.tr("config"));
                    return;
                }
                if let Err(e) = f(&h, &x.values) {
                    h.toast(&e)
                }
            })
            .with_form(fields)
            .with_icon(action_icon(key))
    }
    fn copy(&self, key: &str, text: String) -> QueryResultAction {
        self.action(key, move |h| {
            h.a.copy(h.c, CopyParams::text(&text));
            Ok(())
        })
    }
    fn open(&self, url: String) -> QueryResultAction {
        self.action("action_open", move |h| {
            if web(&url).is_none() {
                return Err(h.tr("invalid"));
            }
            h.a.open_url(h.c, OpenUrlOption::new(&url));
            Ok(())
        })
    }
    fn go(&self, label: &str, query: String) -> QueryResultAction {
        self.action(label, move |h| {
            h.a.change_query(h.c, PlainQuery::input(&query));
            Ok(())
        })
        .with_prevent_hide(true)
    }
    fn field(&self, k: &str, v: &str, lines: i32) -> V {
        json!({"Type":"textbox","Value":{"Key":k,"Label":self.tr(k),"DefaultValue":v,"MaxLines":lines}})
    }
    fn select(&self, k: &str, v: &str, opts: &Options) -> V {
        json!({"Type":"select","Value":{"Key":k,"Label":self.tr(k),"DefaultValue":v,"Options":opts.iter().map(|(id,label)|json!({"Label":label,"Value":id})).collect::<Vec<_>>()}})
    }
    fn filter(&self, k: &str, title: &str, default: &str, opts: Options) -> QueryRefinement {
        QueryRefinement::single_select(
            k,
            self.tr(title),
            opts.into_iter()
                .map(|(id, label)| QueryRefinementOption::new(id, label))
                .collect(),
        )
        .with_default_value(vec![default.into()])
    }
    fn remove(&self, id: String) -> QueryResultAction {
        self.form("delete", vec![self.field("confirm", "", 1)], move |h, f| {
            if get(f, "confirm") != "DELETE" {
                return Err(h.tr("invalid"));
            }
            mutate(h, &id, V::Null).map(drop)
        })
    }
    fn changed(&self) {
        DB.with_borrow_mut(|db| {
            db.pending = None;
            self.persist(db)
        });
        self.schedule("startup");
        self.refresh()
    }
}
fn row(title: &str, icon: WoxImage, actions: Vec<QueryResultAction>) -> QueryResult {
    QueryResult::new(title).with_icon(icon).with_actions(
        actions
            .into_iter()
            .enumerate()
            .map(|(i, a)| a.with_default(i == 0))
            .collect(),
    )
}
fn sync_actions(h: &Host, denied: bool) -> Vec<QueryResultAction> {
    let mut actions = vec![h
        .action("sync", |h| {
            h.schedule("manual");
            Ok(())
        })
        .with_prevent_hide(true)];
    permission(h, &mut actions);
    if denied {
        actions.reverse()
    }
    actions
}
fn tag_rows(
    h: &Host,
    counts: BTreeMap<String, usize>,
    term: &str,
    prefix: &str,
) -> Vec<QueryResult> {
    let mut tags: Vec<_> = counts
        .into_iter()
        .filter(|(t, _)| {
            t.to_lowercase()
                .contains(&term.trim_start_matches('#').to_lowercase())
        })
        .collect();
    tags.sort_by_key(|x| std::cmp::Reverse(x.1));
    tags.into_iter()
        .take(100)
        .map(|(t, n)| {
            row(
                &format!("#{t} · {n}"),
                icon("rows", "tag"),
                vec![
                    h.go("view", format!("{prefix} #\"{t}\"")),
                    h.copy("tags", t.clone()),
                ],
            )
            .with_identity_key(format!("tag:{t}"))
        })
        .collect()
}
fn page_terms(raw: &str) -> (usize, Vec<String>) {
    let mut page = 0;
    let mut tokens = words(&raw.to_lowercase());
    tokens.retain(|t| {
        if let Some(n) = t.strip_prefix("p:").and_then(|n| n.parse::<usize>().ok()) {
            page = n.saturating_sub(1);
            false
        } else {
            true
        }
    });
    (page, tokens)
}
fn restore_row(h: &Host, key: &str) -> Option<QueryResult> {
    if h.token.is_empty() || h.base.is_empty() {
        return None;
    }
    DB.with_borrow_mut(|db| {
        if let Some(tag) = key.strip_prefix("tag:") {
            return render(h, db, &Query::default(), "tags", tag)
                .0
                .into_iter()
                .find(|r| r.identity_key == key);
        }
        restore_item(h, db, key)
    })
}
fn paginate<T>(
    h: &Host,
    q: &Query,
    items: &[T],
    page: usize,
    mut render: impl FnMut(&T) -> QueryResult,
) -> Vec<QueryResult> {
    let offset = page.saturating_mul(40);
    let mut rows: Vec<_> = items
        .iter()
        .skip(offset)
        .take(40)
        .map(&mut render)
        .collect();
    if items.len() > offset.saturating_add(40) {
        let raw = q
            .raw_query
            .split_whitespace()
            .filter(|w| !w.starts_with("p:"))
            .collect::<Vec<_>>()
            .join(" ");
        rows.push(row(
            &h.tr("next"),
            plugin_icon(),
            vec![h.go("next", format!("{raw} p:{}", page + 2))],
        ))
    }
    rows
}
#[derive(Default)]
struct Plugin;
impl WoxPlugin for Plugin {
    fn init(&mut self, c: &Context, a: &WoxApi, _: InitParams) -> PluginResult<()> {
        a.on_mru_restore(c, |c, a, m| {
            let h = Host::new(c, a);
            h.restore();
            let key = legacy_key(&h, &m.context_data)?;
            restore_row(&h, &key)
        });
        let start = |c: &Context, a: &WoxApi| {
            let h = Host::new(c, a);
            a.create_alarm(
                c,
                CreateAlarmOption::repeating("tick", h.interval() as i64 * 1000)
                    .persist_across_sessions(false),
            );
            h.restore();
        };
        start(c, a);
        a.on_setting_changed(c, move |c, a, _, _| {
            start(c, a);
            Host::new(c, a).schedule("startup")
        });
        Ok(())
    }
    fn on_alarm(&mut self, c: &Context, a: &WoxApi, alarm: PluginAlarm) -> PluginResult<()> {
        let h = Host::new(c, a);
        if h.base.is_empty() || h.token.is_empty() {
            return Ok(());
        }
        h.restore();
        DB.with_borrow_mut(|db| {
            if alarm.name == "image" {
                return images(&h, db);
            }
            if alarm.name == "page" && db.pending.is_none() {
                return;
            }
            if alarm.name == "tick" {
                db.elapsed += h.interval()
            }
            let full = alarm.name == "manual" || db.elapsed >= 900 || db.data["complete"] != true;
            if alarm.name == "manual" {
                db.pending = None
            }
            // Limit each alarm dispatch to one page. Only publish a complete snapshot.
            let mut job = db
                .pending
                .take()
                .unwrap_or_else(|| SyncJob::start(&db.data, full));
            match job.step(&h, &db.data) {
                Ok(false) => {
                    db.pending = Some(job);
                    h.schedule("page");
                    return;
                }
                Ok(true) => {
                    if job.full {
                        db.elapsed = 0
                    }
                    job.data["complete"] = V::Bool(true);
                    db.data = job.data;
                    db.error.clear();
                    db.permission_denied = false;
                    h.persist(db)
                }
                Err(e) => {
                    db.error = e;
                    db.permission_denied = h.permission_denied.get();
                }
            }
            h.refresh()
        });
        Ok(())
    }
    fn query(&mut self, c: &Context, a: &WoxApi, q: Query) -> PluginResult<QueryResponse> {
        let h = Host::new(c, a);
        if h.base.is_empty() || h.token.is_empty() {
            return Ok(QueryResponse::from_results(vec![row(
                &h.tr("config"),
                plugin_icon(),
                vec![],
            )]));
        }
        h.restore();
        Ok(DB.with_borrow_mut(|db| {
            let (cmd, raw) = command(&q);
            let (mut rows, filters) = if cmd == "sync" {
                (vec![], vec![])
            } else {
                render(&h, db, &q, cmd, raw)
            };
            if cmd == "sync" || !db.error.is_empty() || rows.is_empty() {
                let label = if cmd == "sync" {
                    "sync"
                } else if !db.error.is_empty() {
                    "error"
                } else if db.data.is_null() {
                    "loading"
                } else {
                    "empty"
                };
                let actions = sync_actions(&h, db.permission_denied);
                let image = match cmd {
                    "tags" | "archive" if db.error.is_empty() => {
                        icon("rows", if cmd == "tags" { "tag" } else { "archived" })
                    }
                    _ if label == "empty" => plugin_icon(),
                    _ => icon("rows", "sync"),
                };
                rows.push(row(&h.tr(label), image, actions).with_subtitle(&db.error))
            }
            for (i, r) in rows.iter_mut().enumerate() {
                r.score = 10000 - i as i64;
                if !r.identity_key.is_empty() {
                    r.restore = Some(
                        QueryResultRestore::new()
                            .with_dynamic(true)
                            .with_data(HashMap::from([("owner".into(), h.owner.clone())])),
                    );
                }
            }
            QueryResponse::from_results(rows).with_refinements(filters)
        }))
    }
    fn restore_query_result(
        &mut self,
        c: &Context,
        a: &WoxApi,
        request: RestoreQueryResultRequest,
    ) -> PluginResult<Option<QueryResult>> {
        let h = Host::new(c, a);
        if request.data.get("owner").is_some_and(|o| *o != h.owner) {
            return Ok(None);
        }
        h.restore();
        Ok(restore_row(&h, &request.identity_key))
    }
    fn on_manifest_tool(
        &mut self,
        c: &Context,
        a: &WoxApi,
        handler: &str,
        o: InvokePluginToolHandlerOption,
    ) -> InvokePluginToolHandlerResult {
        let h = Host::new(c, a);
        h.restore();
        let result = if h.base.is_empty() || h.token.is_empty() {
            Err(h.tr("config"))
        } else {
            tool(&h, handler, V::Object(o.arguments))
        };
        match result {
            Ok(V::Object(v)) => InvokePluginToolHandlerResult::ok(v),
            Err(e) => InvokePluginToolHandlerResult::err("REQUEST_FAILED", e),
            _ => InvokePluginToolHandlerResult::err("INVALID_OUTPUT", handler),
        }
    }
}
wox_plugin::export_wox_plugin!(Plugin);

#[cfg(test)]
mod contract {
    use super::*;
    #[test]
    fn icons_and_transport_errors() {
        let image = plugin_icon();
        assert_eq!(image.image_type, WoxImageType::Base64);
        assert!(image.image_data.starts_with("data:image/png;base64,"));
        for key in [
            "action_open",
            "edit",
            "action_copy",
            "sync",
            "delete",
            "view",
        ] {
            assert_eq!(action_icon(key).image_type, WoxImageType::Svg, "{key}");
        }
        let c = Context::new("test", "http");
        let h = Host::new(&c, &WoxApi);
        let response = HttpFetchResult {
            err_code: HttpFetchErrorCode::PermissionDenied,
            blocked_host: "memo.example:5230".into(),
            err_msg: "access denied".into(),
            ..Default::default()
        };
        let msg = h.response(response).unwrap_err();
        for part in ["PermissionDenied", "memo.example:5230", "access denied"] {
            assert!(msg.contains(part));
        }
        assert!(h.permission_denied.get());
        let offline = HttpFetchResult {
            err_code: HttpFetchErrorCode::Offline,
            ..Default::default()
        };
        assert!(h.response(offline).unwrap_err().contains("Offline"));
        assert!(!h.permission_denied.get());
    }
    #[test]
    fn manifest_and_translations() {
        let m = manifest();
        assert_eq!(m["Author"], "YeeChak");
        assert_eq!(m["Runtime"], "WASM");
        assert_eq!(m["MinWoxVersion"], "2.5.2");
        assert_eq!(m["Version"], env!("CARGO_PKG_VERSION"));
        assert_eq!(m["Entry"], format!("{}.wasm", env!("CARGO_CRATE_NAME")));
        let en = m["I18n"]["en_US"].as_object().unwrap();
        let zh = m["I18n"]["zh_CN"].as_object().unwrap();
        assert!(en.keys().eq(zh.keys()));
        for value in en.values().chain(zh.values()) {
            assert!(!value.as_str().unwrap().is_empty())
        }
        fn check(v: &V, en: &serde_json::Map<String, V>) {
            match v {
                V::Object(map) => map.values().for_each(|v| check(v, en)),
                V::Array(list) => list.iter().for_each(|v| check(v, en)),
                V::String(text) => {
                    if let Some(k) = text.strip_prefix("i18n:") {
                        assert!(en.contains_key(k), "missing {k}")
                    }
                }
                _ => {}
            }
        }
        check(m, en);
        for t in list(&m["PluginTools"]) {
            assert_eq!(t["Handler"], t["Name"]);
            assert_eq!(t["InputSchema"]["type"], "object")
        }
        for def in list(&m["SettingDefinitions"]) {
            assert_ne!(def["Type"], "dynamic")
        }
    }
    #[test]
    fn aliases_and_paging() {
        let q = Query {
            search: "标签 rust".into(),
            ..Default::default()
        };
        assert_eq!(command(&q), ("tags", "rust"));
        assert_eq!(
            page_terms("p:3 #\"Deep Work\" -no"),
            (2, vec!["#deep work".into(), "-no".into()])
        );
    }
}
