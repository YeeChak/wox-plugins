# Wox Plugins

[English](README.md) | 简体中文

在 [Wox](https://github.com/Wox-launcher/Wox) 里切换窗口、记笔记、搜索书签，或用自然语言选择插件。Memos 与 Raindrop.io 提供原生 **Rust/WASM** 插件包（`.wox`，无需 Node.js 运行时），Window Walker 与 Decision Router 为单文件 Python 插件，均可按需安装。

[下载最新版本](https://github.com/YeeChak/wox-plugins/releases/latest) · [提交问题](https://github.com/YeeChak/wox-plugins/issues) · [开发与维护规范](AGENTS.md)

## 插件一览

| 插件 | 形式 | 触发词 | 常用试一试 | 核心能力 | 平台 |
| --- | --- | --- | --- | --- | --- |
| [Memos](rust/crates/wox-plugin-memos) | Rust/WASM (`.wox`) | `mm`、`memo` | `mm + 灵感`、`mm new`、`mm tags` | 本地优先索引、回车速记与多行编辑、归档/置顶、同源私密图片预览与 AI 工具 | Windows / macOS / Linux |
| [Raindrop.io](rust/crates/wox-plugin-raindrop) | Rust/WASM (`.wox`) | `rd` | `rd recent`、`rd save`、`rd trash` | 本地优先模糊搜索、网站 favicon、收藏夹/回收站筛选、多字段编辑/收藏表单与 AI 工具 | Windows / macOS / Linux |
| [Window Walker](plugins/Wox.Plugin.WindowSwitcher.py) | Python 单文件 (`.py`) | `ww` | `ww 微信`、`ww back`、`ww preview` | 标题/应用名/拼音/首字母秒切窗口、快捷槽位、DWM 实时预览与跨虚拟桌面 | Windows |
| [Decision Router](plugins/Wox.Plugin.DecisionRouter.py) | Python 单文件 (`.py`) | `*`、`dr`、`ask` | `dr 搜索书签里的 Python` | 按已安装插件目录做自然语言路由推荐，支持可选上下文感知 | Windows / macOS / Linux |

## 界面预览

### Memos

![Memos 截图](images/screenshot-memos.jpg)

### Raindrop.io

![Raindrop.io 截图](images/screenshot-raindrop.jpg)

### Window Walker

![Window Walker 截图](images/screenshot-window-walker.png)

![Window Walker 搜索截图](images/screenshot-window-walker-search.png)

### Decision Router

![Decision Router 截图](images/screenshot-decision-router.png)

## 安装与更新

以上四个插件也已上架官方 **Wox 插件商店**（其中 Memos 商店名称为 **Memos 本地增强版** / **Memos Local**，以与官方内置 Memos 插件区分）。

### Rust/WASM 插件（Memos、Raindrop.io）

1. 使用 **Wox 2.5.2** 或更高版本（原生支持 WASM 沙箱，无需安装 Node.js）。
2. 从 [Releases](https://github.com/YeeChak/wox-plugins/releases/latest) 下载 `Wox.Plugin.Memos.wox` 或 `Wox.Plugin.RaindropIO.wox`（或对应带版本号包）。
3. 通过 Wox 插件安装功能导入 `.wox` 包；或解压至 Wox 用户数据目录下的 `plugins/<插件ID>@<版本号>`（从源码本地安装可直接运行 `pwsh -File scripts/package-wasm.ps1 -Install`）。
4. 若曾安装旧版单文件 `Wox.Plugin.Memos.js` / `Wox.Plugin.RaindropIO.js`，请先将其从 `plugins/single-file` 移除以避免同 ID 冲突，再重启 Wox。

### Python 单文件插件（Window Walker、Decision Router）

1. 使用 **Wox 2.4.5** 或更高版本，并确认 Wox 可使用 Python 运行环境。
2. 从 [Releases](https://github.com/YeeChak/wox-plugins/releases/latest) 下载对应的 `.py` 文件并保留原文件名。
3. 放到 Wox 用户数据目录下的 `plugins/single-file`（Windows 默认路径示例：`%USERPROFILE%\.wox\wox-user\plugins\single-file`），在插件设置中完成配置后重启 Wox。

可选 SHA-256 校验：在下载目录中运行 `Get-FileHash .\Wox.Plugin.Memos.wox -Algorithm SHA256`，与同一版本的 `SHA256SUMS` 对照。

## 常用快捷键与子命令

- **Memos (`mm` / `memo`)**：`mm + 文本` 或 `mm new 文本` 回车直接速记（`Ctrl+E` 打开多行表单）、`mm tags` 浏览标签、`mm archive` 查看归档、`mm sync` 强制重建索引；编辑表单 `Ctrl+E`，非默认打开模式下 `Ctrl+O` 浏览器打开。
- **Raindrop.io (`rd`)**：`rd 关键词` 本地模糊搜索（支持 `#标签`、`-排除词`、`c:<ID>`、`p:<页码>`）、`rd save [URL #标签]` 收藏当前浏览器标签页或链接、`rd folders`、`rd tags`、`rd unsorted`、`rd trash`、`rd sync`；编辑/带详情收藏 `Ctrl+E`，非默认打开模式下 `Ctrl+O` 打开原网页。
- **Window Walker (`ww`)**：`ww 关键词`、`ww back`、`ww next` / `ww prev`、`ww preview`、`ww slots`、`ww help`。
- **Decision Router (`dr` / `ask`)**：直接输入自然语言或 `dr <需求>`、`dr plugins` 查看已识别插件列表。

## 配置与隐私

- **Memos**：填写实例根地址（例如 `https://memos.example.com`，无需附加 API 路径）和访问令牌。首次同步自建域名时，点击结果中的「允许访问服务器并同步」授予 Wox 网络权限。
- **Raindrop.io**：在 Raindrop.io 的 Integrations 设置里创建 Test token，填入插件设置。默认保存收藏夹支持填写唯一名称或 ID（留空保存至未分类）。
- **Window Walker**：无需 API 密钥。可在设置里按应用或标题排除窗口，插件工具同样遵守排除规则；可选配置 `VirtualDesktopAccessor.dll` 开启跨虚拟桌面切换。
- **Decision Router**：按路由模式配置 Liquid 或 SubQ 的 API 密钥。**全局路由默认开启**，符合条件的查询文本和插件选项可能发送给模型服务；仅希望手动触发时可关闭「全局识别自然语言指令」。额外上下文共享默认关闭，开启后可能发送应用名、页面路径、选区片段及搜索结果摘要。

Memos 和 Raindrop.io 默认使用内存索引；启用「启用本地明文缓存」后可在重启后复用索引，关闭该选项会停止读写（已有缓存不会自动清除）。Memos 默认开启「预览区显示图片附件」，仅在内存中缓存同源图片附件（鉴权信息严格限制发送到已配置的 Memos 实例同源地址，外链图片不附带任何凭据），不需要时可在设置中关闭。Memos 和 Decision Router 的远程接口须使用 HTTPS，仅本机回环地址允许 HTTP。

## 从源码构建与维护

仓库结构、不变量、自测命令与发布流程详见 [AGENTS.md](AGENTS.md)。构建 Rust/WASM 插件需要 Rust 工具链与 `wasm32-wasip1` 目标：

```powershell
rustup target add wasm32-wasip1
pwsh -File scripts/package-wasm.ps1          # 打包 .wox 到 rust/target/packages/
pwsh -File scripts/package-wasm.ps1 -Install # 打包并安装到本机 Wox 插件目录
```

提交问题时请注明 Wox 版本、操作系统、插件版本及复现步骤，并先移除访问令牌、私人链接和笔记正文。

## 许可

原创代码使用 [MIT 许可证](LICENSE)。Window Walker 内嵌的汉字读音数据源自 ICU 76.1，适用文件中保留的 [Unicode 版权及许可声明](plugins/Wox.Plugin.WindowSwitcher.py#L715-L736)。
