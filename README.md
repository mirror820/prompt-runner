# prompt-runner

在 ChatGPT 和 Codex 中用中文整理需求。用日常语言说明目标，助手会整理出任务指令，按你的选择执行或交付提示词。

## 在 ChatGPT 中使用

**想在普通聊天中自动使用？** [打开精简版指令，复制全文](chatgpt/custom-instructions.txt) · [直接下载 TXT](https://github.com/mirror820/prompt-runner/releases/download/v2.2.1/custom-instructions.txt)

1. 进入 ChatGPT 设置，打开「个性化 → 自定义指令」，如有自定义开关请开启。
2. 保留你原有的指令，将下载的文字合并进去并保存。空间不足时先备份原文，再按需要精简。
3. 新开普通聊天，直接说“帮我选一家适合安静看书的咖啡馆”。精简版默认自动执行，缺少关键条件时会先问。说“切换模式”可以重选。此设置会影响其他普通聊天，不需要时删掉新增文字。

**已有 Skills 入口？** [下载完整技能 ZIP](https://github.com/mirror820/prompt-runner/releases/download/v2.2.1/prompt-runner.zip) · [查看 SKILL.md](SKILL.md)

进入「Plugins → Skills → Add → Upload from your computer」，按页面支持的格式上传。若不接受 ZIP，可在页面允许时选择解压出的 SKILL.md，或通过 Create with editor 粘贴正文。实际导入格式以账号页面为准。检查内容并确认安装。完整版首次使用时会询问模式。安装后 ChatGPT 可按任务自动选用，未触发时可以明确说“使用 prompt-runner”。

两种方式选一种即可。仅下载、在聊天里附上文件或安装到本机 Codex 都不会自动修改 ChatGPT 账号。自定义指令是精简版，Skills 入口取决于账号和工作区。下载后更新需重新导入。

[OpenAI 自定义指令说明](https://help.openai.com/en/articles/8096356-chatgpt-custom-instructions) · [OpenAI Skills 说明](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)

## 在 Codex 中快速试用

可以这样开始。

> $prompt-runner 主要想找个安静的地方读书，顺便喝咖啡。只根据下面的信息推荐一家。甲店离得近、音乐响，乙店设有静音区、有咖啡，丙店有折扣、座位情况未知。

首次使用时可选三种模式。也可以在请求里直接指定。

| 模式 | 使用示例 | 交付内容 |
| --- | --- | --- |
| 自动执行 | 直接帮我做，把会议记录整理成行动表 | 行动表，缺失的负责人或期限标为待定 |
| 展示并执行 | 先展示提示词再执行，把这段说明改给新手看 | 可复制的提示词和改写后的正文 |
| 仅生成提示词 | 只写提示词，帮我设计一个旅行规划任务 | 带可填字段的提示词，不启动旅行查询 |

同一对话中说“切换模式”即可重选。说“这次只给提示词”只影响当前任务。遇到会改变结果的偏好，助手会优先问一个关键问题。说“你来定”可以跳过可选追问。

## 安装到 Codex

需要 Git。目标目录不存在时，按你的系统选择一条命令。已安装的用户请先备份本地修改，避免覆盖。

**Windows PowerShell**

```powershell
git clone --branch v2.2.1 --depth 1 https://github.com/mirror820/prompt-runner.git "$HOME/.codex/skills/prompt-runner"
```

**macOS / Linux**

```sh
git clone --branch v2.2.1 --depth 1 https://github.com/mirror820/prompt-runner.git "${CODEX_HOME:-$HOME/.codex}/skills/prompt-runner"
```

也可以下载 GitHub Release 页的 Source code (zip)（不要选上面的 ChatGPT 附件），解压后将含有 `SKILL.md` 和 `agents/` 的目录改名为 `prompt-runner`，放进 Codex 用户技能目录。自定义了 `CODEX_HOME` 时使用其下的 `skills` 目录。打开新会话，输入 `$prompt-runner` 试用。

## v2.2 的改进

- 优先满足硬性条件和主要目标，再考虑附加偏好。
- 比较候选时核实能改变结论的信息，区分已知事实、估计和未知情况。
- 对简单任务精简回答，完成后不追加无关问卷。

本项目只包含指令与界面配置，无需额外运行脚本。联网、文件处理和外部操作取决于当前助手的工具与授权。实际表现会随模型和上下文变化，不保证每次自动触发或节省时间。

[MIT 许可证](LICENSE)
