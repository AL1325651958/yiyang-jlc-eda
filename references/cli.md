# 嘉立创 EDA 内置 CLI

用专业版桌面客户端的 `lceda-pro`（国内版）或 `easyeda-pro`（国际版）。命令和 API 以本机为准；浏览器版没有此 CLI，不擅自安装或升级客户端。详见[官方 Agent 指南](https://prodocs.lceda.cn/docs/cli-for-ai.md)。

1. **发现。** 用 `lceda-pro --help` 记录版本；先查各子命令的 `--help`，再运行 `doctor`。`ok:true` 但 `value.connected:false` 不代表已连接。Windows PowerShell 若读不到输出，用 `Start-Process -Wait -PassThru -RedirectStandardOutput <文件>` 捕获，另查退出码。
2. **定位。** 用 `session list` 列会话，目标不明才询问，不取第一项。打开新会话先查 `open --help`，只打开任务指定的工程。用 `doc api` 确认 `DMT_Project.getCurrentProjectInfo` 与 `DMT_SelectControl.getCurrentDocumentInfo`，再用 `invoke` 只读探测工程、活动页和文档类型。
3. **执行。** 用 `doc api` 查操作签名，把 JS 写入文件，通过 `invoke --session <本次会话ID> --code-file <脚本>` 执行。编辑前备份，每次写入在调用内重新核对工程及文档 UUID，不符即中止。检查退出码、顶层 `ok` 和 `value` 的业务结果；超时先读回，不换通道盲目重放。
4. **验证。** 使用本机可用的就绪 API，分别确认图页打开、画布/拓扑一致、源数据落盘（查 `waitForDocumentReady`、`waitForAllDocsConsistent`、`waitForPersistReady`）。再独立回读图元、网表、规则检查或实际导出文件；无可靠证据就记为未验证。只关闭自己创建且已不再需要的会话，不关闭用户窗口。

CLI 不可用时说明限制；若任务不强制用 CLI，可改用[备用网关](connection.md)。网关结果不计为 CLI 验证。
