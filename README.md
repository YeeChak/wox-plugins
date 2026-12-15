# Wox Plugins

English | [简体中文](README.zh-CN.md)

Switch windows, capture notes, search bookmarks, or route natural-language queries to installed plugins directly inside [Wox](https://github.com/Wox-launcher/Wox). **Memos** and **Raindrop.io** ship as native **Rust/WASM** plugin packages (`.wox`, no Node.js required), while **Window Walker** and **Decision Router** ship as single-file Python plugins. Install whichever ones you need.

[Latest Release](https://github.com/YeeChak/wox-plugins/releases/latest) · [Report an Issue](https://github.com/YeeChak/wox-plugins/issues) · [Maintenance Guide](AGENTS.md)

## Plugins

| Plugin | Format | Trigger | Try It | Key Features | Platform |
| --- | --- | --- | --- | --- | --- |
| [Memos](rust/crates/wox-plugin-memos) | Rust/WASM (`.wox`) | `mm`, `memo` | `mm + idea`, `mm new`, `mm tags` | Local-first index, 1-Enter quick capture & multi-line editor, archive/pin, same-origin private image preview, and AI tools | Windows / macOS / Linux |
| [Raindrop.io](rust/crates/wox-plugin-raindrop) | Rust/WASM (`.wox`) | `rd` | `rd recent`, `rd save`, `rd trash` | Local-first fuzzy search, website favicons, collection/trash filters, multi-field edit & save forms, and AI tools | Windows / macOS / Linux |
| [Window Walker](plugins/Wox.Plugin.WindowSwitcher.py) | Single-file Python (`.py`) | `ww` | `ww code`, `ww back`, `ww preview` | Instant window switching by title/app/pinyin/initials, quick slots, DWM live preview, and virtual desktop support | Windows |
| [Decision Router](plugins/Wox.Plugin.DecisionRouter.py) | Single-file Python (`.py`) | `*`, `dr`, `ask` | `dr find the pdf I downloaded yesterday` | Natural-language routing across installed plugins with optional launcher context awareness | Windows / macOS / Linux |

## Screenshots

### Memos

![Memos screenshot](images/screenshot-memos.jpg)

### Raindrop.io

![Raindrop.io screenshot](images/screenshot-raindrop.jpg)

### Window Walker

![Window Walker screenshot](images/screenshot-window-walker.png)

![Window Walker search screenshot](images/screenshot-window-walker-search.png)

### Decision Router

![Decision Router screenshot](images/screenshot-decision-router.png)

## Installation & Updates

All four plugins are also available in the official **Wox Plugin Store** (Memos is listed as **Memos Local** to distinguish it from the built-in Memos plugin).

### Rust/WASM Plugins (Memos, Raindrop.io)

1. Use **Wox 2.5.2** or later (native WASM sandbox, no Node.js required).
2. Download `Wox.Plugin.Memos.wox` or `Wox.Plugin.RaindropIO.wox` (or the versioned package) from [Releases](https://github.com/YeeChak/wox-plugins/releases/latest).
3. Install the `.wox` package through Wox's plugin installer, or extract it into `<WoxUserData>/plugins/<PluginId>@<Version>` (to build and install locally from source, run `pwsh -File scripts/package-wasm.ps1 -Install`).
4. If you previously installed the legacy single-file `Wox.Plugin.Memos.js` or `Wox.Plugin.RaindropIO.js`, remove it from `plugins/single-file` first to avoid duplicate Plugin ID conflicts, then restart Wox.

### Single-file Python Plugins (Window Walker, Decision Router)

1. Use **Wox 2.4.5** or later and make sure Wox has a working Python runtime configured.
2. Download the desired `.py` file from [Releases](https://github.com/YeeChak/wox-plugins/releases/latest) and keep its original filename.
3. Place it in `<WoxUserData>/plugins/single-file` (default on Windows: `%USERPROFILE%\.wox\wox-user\plugins\single-file`), configure its settings in Wox, and restart Wox.

Optional SHA-256 verification: run `Get-FileHash .\Wox.Plugin.Memos.wox -Algorithm SHA256` in your download directory and compare it against `SHA256SUMS` from the same release.

## Shortcuts & Subcommands

- **Memos (`mm` / `memo`)**: `mm + text` or `mm new text` to quick-capture on Enter (`Ctrl+E` opens the multi-line editor form), `mm tags` to browse tags, `mm archive` to view archived memos, `mm sync` to rebuild the local index; `Ctrl+E` edits a memo and `Ctrl+O` opens it in the browser when Copy is set as the default action.
- **Raindrop.io (`rd`)**: `rd keyword` for local fuzzy search (supports `#tag`, `-exclude`, `c:<id>`, `p:<page>`), `rd save [URL #tag]` to save the active browser tab or a URL, `rd folders`, `rd tags`, `rd unsorted`, `rd trash`, `rd sync`; `Ctrl+E` opens the edit / save-with-details form and `Ctrl+O` opens the original URL when Copy is the default action.
- **Window Walker (`ww`)**: `ww keyword`, `ww back`, `ww next` / `ww prev`, `ww preview`, `ww slots`, `ww help`.
- **Decision Router (`dr` / `ask`)**: type natural language directly (when global routing is enabled) or use `dr <request>`, and `dr plugins` to inspect the detected plugin catalog.

## Configuration & Privacy

- **Memos**: Enter your instance base URL (for example `https://memos.example.com`, without an API suffix) and a Personal Access Token. On first sync with a self-hosted domain, click **Allow server access and sync** in the results to grant Wox network permission.
- **Raindrop.io**: Create a Test token in Raindrop.io Integrations settings and paste it into the plugin settings. The default save collection accepts either a unique collection name or numeric ID (leave empty for Unsorted).
- **Window Walker**: No API key required. You can exclude windows by app or title in settings (plugin AI tools respect the same exclusions), and optionally configure `VirtualDesktopAccessor.dll` for cross-virtual-desktop switching.
- **Decision Router**: Configure an API key for Liquid or SubQ depending on your routing mode. **Global routing is enabled by default**, meaning qualifying queries and your installed plugin options may be sent to the configured model service; turn off **Route natural-language queries globally** if you only want manual `dr` / `ask` triggers. Extra context sharing is off by default; when enabled, it may include the active app name, page path, selected text snippet, and search result summary.

Memos and Raindrop.io keep their search index in memory by default. Enabling **Enable plain-text disk cache** persists the index across restarts; disabling it stops reading and writing cache files (existing files are not automatically deleted). Memos enables **Render image attachments in preview** by default and caches same-origin image attachments in memory only (credentials are strictly scoped to the configured Memos server origin; external image links never receive credentials) — you can disable this in settings. Remote endpoints for Memos and Decision Router require HTTPS; HTTP is only allowed for loopback addresses (`localhost`, `127.0.0.1`, `[::1]`).

## Building from Source & Maintenance

See [AGENTS.md](AGENTS.md) for repository layout, security invariants, test commands, and the release process. Building the Rust/WASM plugins requires the Rust toolchain with the `wasm32-wasip1` target:

```powershell
rustup target add wasm32-wasip1
pwsh -File scripts/package-wasm.ps1          # Package .wox archives into rust/target/packages/
pwsh -File scripts/package-wasm.ps1 -Install # Package and install into the local Wox plugins directory
```

When reporting an issue, please include your Wox version, OS, plugin version, and reproduction steps, and redact any API tokens, private URLs, or personal note content.

## License

Original code is licensed under the [MIT License](LICENSE). Embedded Chinese character pronunciation data in Window Walker is derived from ICU 76.1 under the [Unicode copyright and license notice](plugins/Wox.Plugin.WindowSwitcher.py#L715-L736) preserved in that file.
