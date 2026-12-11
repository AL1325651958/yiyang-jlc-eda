# yiyang-jlc-eda

Yiyang 的嘉立创 EDA 专业版 Skill：将原理图和 PCB 绘制规范，与内置 CLI 接入、备用 API 网关、图元编辑、检查及工程导出方式放在同一个技能包中。

## 包含内容

- [设计规范与入口](SKILL.md)：选型确认、A4 模块原理图、Net 标签、专用电源符号、紧凑标注、器件对齐、逐脚丝印及手工走线要求。
- [CLI 操作](references/cli.md)：默认入口，发现会话、核对工程和文档、通过 invoke 执行及独立回读验证。
- [备用连接与重连](references/connection.md)：探测本地桥接服务、识别 EDA 窗口、核对工程和活动文档，以及错误处理。
- [实际操作流程](references/operations.md)：器件库、符号与封装、原理图导入 PCB、布局和板框、手工布线、铺铜、DRC、网络一致性及原生工程导出。
- [API 速查](references/api-usage.md)：常用签名、单位、枚举和异步图元修改方式；接口快照基于 `easyeda-api` 1.1.36，按需核对当前官方文档。
- `scripts/eda_bridge.py`：Python 标准库客户端，执行前核对工程和文档 UUID，多窗口时要求明确目标。
- `scripts/bridge-server.mjs`：本地 API 桥接服务，监听 `127.0.0.1`。来源见 [第三方说明](THIRD_PARTY_NOTICES.md)。

禁止自动布线及自动寻路；禁止锐角走线，尽量避免直角转弯，通过微调线段减少多余拐点。几何检查基于实际铜线交点、分支及焊盘/过孔附近，不只检查脚本中的单条路径。

## 使用

将本仓库的 Skill 内容放入支持 `SKILL.md` 的工具技能目录，目录名使用 `yiyang-jlc-eda`。也可解压 [打包技能](https://github.com/AL1325651958/yiyang-jlc-eda/blob/main/dist/yiyang-jlc-eda.skill) 后使用；`.skill` 是 ZIP，解压后的顶层目录即该技能目录。

在对话中使用 `$yiyang-jlc-eda`，或明确要求按该 Skill 连接嘉立创 EDA、绘制或修改工程。开始时读取 `SKILL.md`，按任务查阅关联说明。

实际 EDA 操作默认使用专业版桌面客户端内置的 `lceda-pro`（国内版）或 `easyeda-pro`（国际版）CLI。先查本机帮助、运行诊断并列出会话，再按 [CLI 操作](references/cli.md) 核对目标工程和活动文档。通过 `invoke --session <本次会话ID> --code-file <脚本>` 执行 eda API；CLI 仍调用 eda API。

CLI 不可用且任务允许替代时，才使用 [备用 API 网关](references/connection.md)。备用桥接需要 API 网关扩展、Node.js 18+ 和 Python 3.8+；窗口与工程标识从本次探测取得。网关结果不能算作 CLI 验证。

本仓库交付可复用 Skill，包含真实案例截图及验收摘要，其中的历史对象标识仅用于定位案例，不作为当前操作目标；不包含完整板卡工程、账号信息或运行日志。

## 更新打包

```powershell
python scripts/package_skill.py --output dist/yiyang-jlc-eda.skill
```

打包脚本仅收录 Skill、说明、引用的 PNG/JSON 证据、运行依赖清单及脚本，不收录 `.git`、`node_modules`、日志、会话快照或旧技能包。修改后应校验技能入口和引用，运行受影响脚本的实际检查，再重新打包。
