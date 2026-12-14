# Wox Plugins

在 [Wox](https://github.com/Wox-launcher/Wox) 里切换窗口、记笔记、搜索书签，或用自然语言选择插件。Memos 与 Raindrop.io 提供原生 **Rust/WASM** 插件包（`.wox`，无需 Node.js 运行时），Window Walker 与 Decision Router 为单文件 Python 插件，均可按需安装。

[下载最新版本](https://github.com/YeeChak/wox-plugins/releases/latest) · [反馈问题](https://github.com/YeeChak/wox-plugins/issues)

| 插件 | 形式 | 试一试 | 功能 | 平台 |
| --- | --- | --- | --- | --- |
| [Memos](rust/crates/wox-plugin-memos) | Rust/WASM (`.wox`) | `mm new`、`mm tags` | 本地优先速记、搜索、编辑、归档、同源私密图片预览与 AI 工具，也可用 `memo` 触发 | Windows / macOS / Linux |
| [Raindrop.io](rust/crates/wox-plugin-raindrop) | Rust/WASM (`.wox`) | `rd recent`、`rd save` | 本地优先搜索书签、浏览收藏夹与回收站、编辑、收藏网页与 AI 工具 | Windows / macOS / Linux |
| [Window Walker](plugins/Wox.Plugin.WindowSwitcher.py) | Python 单文件 (`.py`) | `ww 微信`、`ww back` | 按标题、应用名、拼音或首字母切换窗口，支持预览和跨虚拟桌面操作 | Windows |
| [Decision Router](plugins/Wox.Plugin.DecisionRouter.py) | Python 单文件 (`.py`) | `dr 搜索书签里的 Python` | 根据已安装的插件推荐操作，也可用 `ask` 触发 | Windows / macOS / Linux |

## 安装与更新

### Rust/WASM 插件（Memos、Raindrop.io）

1. 使用 **Wox 2.5.2** 或更高版本（原生支持 WASM 插件，无需安装 Node.js）。
2. 从 [Releases](https://github.com/YeeChak/wox-plugins/releases/latest) 下载 `Wox.Plugin.Memos@2.0.0.wox` 或 `Wox.Plugin.RaindropIO@2.0.0.wox`。
3. 通过 Wox 插件安装功能安装 `.wox` 包；或将压缩包解压到 Wox 用户数据目录下的 `plugins/<插件ID>@<版本号>`（从源码本地构建可直接运行 `pwsh -File scripts/package-wasm.ps1 -Install`）。
4. 若曾安装旧版单文件 `Wox.Plugin.Memos.js` / `Wox.Plugin.RaindropIO.js`，请先将其从 `plugins/single-file` 移除以避免同 ID 冲突，再重启 Wox。

### Python 单文件插件（Window Walker、Decision Router）

1. 使用 Wox 2.4.5 或更高版本，并确认 Wox 可使用 Python 运行环境。
2. 从 [Releases](https://github.com/YeeChak/wox-plugins/releases/latest) 下载对应的 `.py` 文件并保留原文件名。
3. 放到 Wox 用户数据目录下的 `plugins/single-file`（Windows 默认路径示例：`%USERPROFILE%\.wox\wox-user\plugins\single-file`），在插件设置中完成配置后重启 Wox。

可选校验方式：在下载目录中运行 `Get-FileHash .\Wox.Plugin.Memos@2.0.0.wox -Algorithm SHA256`，与同一版本的 `SHA256SUMS` 对照。

## 从源码构建 WASM 插件

需要 Rust 工具链与 `wasm32-wasip1` 目标：

```powershell
rustup target add wasm32-wasip1
pwsh -File scripts/package-wasm.ps1          # 仅打包 .wox 到 rust/target/packages/
pwsh -File scripts/package-wasm.ps1 -Install # 打包并安装到本机 Wox 插件目录
```

## 配置与隐私

- **Memos**：填写实例根地址（例如 `https://memos.example.com`，无需附加 API 路径）和访问令牌。首次同步自建域名时，点击结果中的「允许访问服务器并同步」授予 Wox 网络权限。输入 `mm sync` 手动同步。
- **Raindrop.io**：在 Raindrop.io 的 Integrations 设置里创建 Test token，填入插件设置。输入 `rd sync` 更新索引。设置页默认保存收藏夹支持填写唯一名称或 ID（留空保存至未分类）。
- **Window Walker**：无需 API 密钥。输入 `ww help` 查看用法。可在设置里按应用或标题排除窗口，插件工具同样遵守排除规则。
- **Decision Router**：按路由模式配置 Liquid 或 SubQ 的 API 密钥。**全局路由默认开启**，符合条件的查询文本和插件选项可能发送给模型服务。仅希望手动触发时，请关闭「全局识别自然语言指令」。额外上下文共享默认关闭，开启后可能发送应用名、页面路径、选区片段及搜索结果摘要。

Memos 和 Raindrop.io 默认使用内存索引。启用「启用本地明文缓存」后可在重启后复用索引，缓存可能包含笔记正文或书签；关闭该选项会停止读写，旧缓存不会自动清除。Memos 默认开启「预览区显示图片附件」，会在内存中缓存同源图片附件以供预览（鉴权信息仅发送至已配置的 Memos 实例同源地址，外链图片不附带任何凭据），不需要时可在设置中关闭。Memos 和 Decision Router 的远程接口须使用 HTTPS，仅本机回环地址允许 HTTP。

提交问题时请注明 Wox 版本、操作系统、插件版本及复现步骤。请先移除访问令牌、私人链接和笔记正文。

## 许可

原创代码使用 [MIT 许可证](LICENSE)。Window Walker 内嵌的汉字读音数据源自 ICU 76.1，适用文件中保留的 [Unicode 版权及许可声明](plugins/Wox.Plugin.WindowSwitcher.py#L715-L736)。
