# AGENTS.md

Repository maintenance guide for human contributors and AI coding agents working on `YeeChak/wox-plugins`.

## Repository Layout

| Path | Role |
| --- | --- |
| `rust/Cargo.toml` | Cargo workspace (`wox-plugin = "=0.1.3"`, target `wasm32-wasip1`, release size optimization) |
| `rust/crates/common.rs` | Shared WASM plugin runtime: host wrapper, chunked disk cache, alarm sync loop, forms, pagination, MRU restore, icons, error formatting |
| `rust/crates/wox-plugin-memos/` | **Memos** (`mm` / `memo`, WASM, `MinWoxVersion: 2.5.2`) — `src/lib.rs`, `src/icons.json`, `plugin.json` |
| `rust/crates/wox-plugin-raindrop/` | **Raindrop.io** (`rd`, WASM, `MinWoxVersion: 2.5.2`) — `src/lib.rs`, `src/icons.json`, `plugin.json` |
| `plugins/Wox.Plugin.WindowSwitcher.py` | **Window Walker** (`ww`, single-file Python, Windows-only) |
| `plugins/Wox.Plugin.DecisionRouter.py` | **Decision Router** (`*` / `dr` / `ask`, single-file Python) |
| `images/` | Store icon assets (`memos.png`, `raindrop.png`, `window-walker.svg`, `decision-router.svg`) and English plugin screenshots (`screenshot-*.png`, `screenshot-*.jpg`) referenced by `Wox-launcher/Wox/store-plugin.json` and the READMEs |
| `scripts/package-wasm.ps1` | Builds `wasm32-wasip1` release binaries, packages both versioned (`@<ver>.wox`) and unversioned (`.wox`) archives, and optionally installs via `-Install` |

## Runtime Architecture Split (Do Not Migrate Python Plugins to WASM)

- **Memos & Raindrop.io → Rust/WASM**: Pure HTTP + local index/cache workloads; fit `wasm32-wasip1` cleanly with zero Node.js dependency.
- **Window Walker → Keep Python**: Depends on Windows Win32/COM APIs (`user32`, `dwmapi`, `SetWinEventHook`, optional `VirtualDesktopAccessor.dll`), which are unavailable inside the WASM sandbox.
- **Decision Router → Keep Python**: Depends on read-only SQLite access to `wox.db`, scanning local plugin directories, reading clipboard/foreground process info, and streaming results, which are restricted or absent in `wox-plugin 0.1.3`.

## Frozen Identifiers & Store Contract

Never regenerate Plugin IDs. Wox settings, MRU history, and `Wox-launcher/Wox/store-plugin.json` bind to these exact UUIDs:

| Plugin | Id | Runtime | Stable Release Asset |
| --- | --- | --- | --- |
| Raindrop.io | `f7b51c3e-633a-4f4a-9842-f6c3a7fd94fa` | `WASM` | `Wox.Plugin.RaindropIO.wox` |
| Memos (Store: Memos Local) | `7c3e9a14-5b2d-4f86-9e41-2d8c6a1f3b70` | `WASM` | `Wox.Plugin.Memos.wox` |
| Window Walker | `54cae6ab-6d94-4f97-967f-8a60d40580c9` | `PYTHON` | `Wox.Plugin.WindowSwitcher.py` |
| Decision Router | `8c4f1d2e-7b6a-4e91-a3c5-9d8e2f10b4a7` | `PYTHON` | `Wox.Plugin.DecisionRouter.py` |

Wox Store CI (`Wox-launcher/Wox/ci/plugin.go`) polls `/releases/latest/download/<Stable Release Asset>` every 3 hours and compares `Version`, `MinWoxVersion`, `Runtime`, and `Permissions` inside the downloadable artifact. Always keep the unversioned `.wox` filenames attached to every GitHub Release.

## Security & Functional Invariants

- **Privacy default (`diskCache`)**: Both Memos and Raindrop default `diskCache` to `"false"` (in-memory index only unless opted in).
- **Memos transport & image auth**:
  - Remote `serverUrl` must use `https://`; `http://` is permitted only for loopback hosts (`localhost`, `127.0.0.1`, `[::1]`).
  - `Authorization` and `Cookie` headers for image attachment downloads must strictly match the configured server origin. Non-same-origin external image links render directly in Markdown without credentials.
  - Support `type` / `mimeType` / `mime_type` and `externalLink` / `external_link` for Memos v0.22–v0.26 compatibility.
  - `HttpFetchErrorCode::PermissionDenied` must surface the error detail and promote "Allow server access and sync" as the default action.
- **Raindrop data isolation & limits**:
  - Trash (`-99`) items must remain strictly disjoint from the main `items` index so normal searches never return trashed bookmarks.
  - Keep sync pagination capped (20 pages / 1,000 items for main index; 4 pages / 200 items for Trash) to avoid API rate limits.
  - Only send validated public DNS hostnames to `https://rdl.ink/favicon/`; invalid/IP/local hosts fall back to the bundled base64 plugin icon.
- **Manifest & i18n parity**:
  - Every `i18n:<key>` reference must exist in both `en_US` and `zh_CN` with identical key sets (enforced by `contract::manifest_and_translations` unit tests).
  - Keep `Author` as `"YeeChak"` in all manifests and headers.
  - Keep `wox-plugin-memos/Cargo.toml`, `wox-plugin-raindrop/Cargo.toml`, and their `plugin.json` `Version` fields synchronized when bumping versions.

## Build, Test & Verification Commands

Run inside `rust/`:

```powershell
cargo fmt --all -- --check
cargo clippy --workspace --all-targets -- -D warnings
cargo test --workspace
cargo build --workspace --target wasm32-wasip1 --release
```

Package (and optionally install locally into `%USERPROFILE%\.wox\wox-user\plugins`):

```powershell
pwsh -NoProfile -ExecutionPolicy Bypass -File scripts/package-wasm.ps1
pwsh -NoProfile -ExecutionPolicy Bypass -File scripts/package-wasm.ps1 -Install
```

Python single-file syntax check:

```powershell
python -B -m py_compile plugins/Wox.Plugin.WindowSwitcher.py plugins/Wox.Plugin.DecisionRouter.py
```

## Release & Git Hygiene

- Use repo-local Git identity `YeeChak <228755639+YeeChak@users.noreply.github.com>`.
- Never commit API tokens, personal bookmarks/notes, unredacted desktop screenshots, local machine user paths, or `rust/target/` artifacts.
- Keep LF line endings (`.gitattributes` enforces `* text=auto eol=lf`).
- When publishing a new GitHub Release:
  1. Bump `Version` in both `Cargo.toml` and `plugin.json` (or the `.py` header) before tagging.
  2. Run `scripts/package-wasm.ps1` and verify all tests pass.
  3. Upload both unversioned (`Wox.Plugin.Memos.wox`, `Wox.Plugin.RaindropIO.wox`) and versioned `.wox` files, both `.py` plugins, and a regenerated `SHA256SUMS`.
  4. If icons change, update `images/` as well so `IconUrl` stays in sync with the packaged manifests.
