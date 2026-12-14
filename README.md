# Wox Plugins

在 [Wox](https://github.com/Wox-launcher/Wox) 里切换窗口、记笔记、搜索书签，或用自然语言选择插件。每个插件都是一个独立文件，可以按需安装。

[下载最新版本](https://github.com/YeeChak/wox-plugins/releases/latest) · [反馈问题](https://github.com/YeeChak/wox-plugins/issues)

| 插件 | 试一试 | 功能 | 平台 |
| --- | --- | --- | --- |
| [Window Walker](plugins/Wox.Plugin.WindowSwitcher.py) | `ww 微信`、`ww back` | 按标题、应用名、拼音或首字母切换窗口，支持预览和跨虚拟桌面操作 | Windows |
| [Memos](plugins/Wox.Plugin.Memos.js) | `mm new`、`mm tags` | 速记、搜索、编辑、归档与图片附件预览，也可用 `memo` 触发 | Windows / macOS / Linux |
| [Raindrop.io](plugins/Wox.Plugin.RaindropIO.js) | `rd recent`、`rd save` | 搜索书签、浏览收藏夹与回收站、编辑和收藏网页 | Windows / macOS / Linux |
| [Decision Router](plugins/Wox.Plugin.DecisionRouter.py) | `dr 搜索书签里的 Python` | 根据已安装的插件推荐操作，也可用 `ask` 触发 | Windows / macOS / Linux |

## 安装与更新

1. 使用 Wox 2.4.5 或更高版本。确认 Wox 能使用对应的 Python 或 Node.js 运行环境。
2. 从 [Releases](https://github.com/YeeChak/wox-plugins/releases/latest) 下载所需的 `.py` 或 `.js` 文件。保留原文件名，无需下载整个仓库。
3. 将文件放到 Wox 用户数据目录下的 `plugins/single-file`。Windows 默认路径示例为 `%USERPROFILE%\.wox\wox-user\plugins\single-file`。如果自定义过数据目录，以实际位置为准。
4. 在 Wox 的插件设置里完成配置，再输入表中的示例。若未出现插件，重启 Wox。更新时替换同名文件，避免同时保留多个版本。

可选校验方式：在下载目录中运行 `Get-FileHash .\Wox.Plugin.Memos.js -Algorithm SHA256`，与同一版本的 `SHA256SUMS` 对照。其他插件替换文件名即可。

## 配置与隐私

- **Window Walker** 无需 API 密钥。输入 `ww help` 查看用法。可在设置里按应用或标题排除窗口，插件工具同样遵守排除规则。
- **Memos** 填写实例地址和访问令牌。使用实例根地址，例如 `https://memos.example.com`，无需附加 API 路径。输入 `mm sync` 手动同步。
- **Raindrop.io** 在 Raindrop.io 的 Integrations 设置里创建 Test token，填入插件设置。输入 `rd sync` 更新索引。
- **Decision Router** 按路由模式配置 Liquid 或 SubQ 的 API 密钥。**全局路由默认开启**，符合条件的查询文本和插件选项可能发送给模型服务。仅希望手动触发时，请关闭「全局识别自然语言指令」。额外上下文共享默认关闭，开启后可能发送应用名、页面路径、选区片段及搜索结果摘要。

Memos 和 Raindrop.io 默认使用内存索引。启用「启用本地明文缓存」后可在重启后复用索引，缓存可能包含笔记正文或书签。关闭该选项会停止读写，旧文件仍会保留。Memos 默认开启「预览区显示图片附件」，会在插件缓存目录中本地缓存同源图片附件以供预览（鉴权信息仅发送至已配置的 Memos 实例），不需要时可在设置中关闭。Memos 和 Decision Router 的远程接口须使用 HTTPS，本机回环地址允许 HTTP。

提交问题时请注明 Wox 版本、操作系统、插件版本及复现步骤。请先移除访问令牌、私人链接和笔记正文。

## 许可

原创代码使用 [MIT 许可证](LICENSE)。Window Walker 内嵌的汉字读音数据源自 ICU 76.1，适用文件中保留的 [Unicode 版权及许可声明](plugins/Wox.Plugin.WindowSwitcher.py#L715-L736)。
