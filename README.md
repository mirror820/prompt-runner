# prompt-runner

在 ChatGPT 和 Codex 中用中文整理需求。用日常语言说明目标，助手会整理出任务指令，按你的选择执行或交付提示词。

**[Codex 全局自动启用](#codex-全局自动启用)** · 安装一次，新聊天默认执行。ChatGPT 请单独按下方说明设置。

## 在 ChatGPT 中使用

**想在普通聊天中自动使用？** [打开精简版指令，复制全文](chatgpt/custom-instructions.txt) · [直接下载 TXT](https://github.com/mirror820/prompt-runner/releases/download/v2.3.0/custom-instructions.txt)

1. 进入 ChatGPT 设置，打开「个性化 → 自定义指令」，如有自定义开关请开启。
2. 保留你原有的指令，将下载的文字合并进去并保存。空间不足时先备份原文，再按需要精简。
3. 新开普通聊天，直接说“帮我选一家适合安静看书的咖啡馆”。精简版默认自动执行，缺少关键条件时会先问。说“切换模式”可以重选。此设置会影响其他普通聊天，不需要时删掉新增文字。

**已有 Skills 入口？** [下载完整技能 ZIP](https://github.com/mirror820/prompt-runner/releases/download/v2.3.0/prompt-runner.zip) · [查看 SKILL.md](SKILL.md)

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

## Codex 全局自动启用

[下载 Codex v2.3.0 安装包](https://github.com/mirror820/prompt-runner/archive/refs/tags/v2.3.0.zip)，解压后在含有 install.py 的目录打开终端。需要 Python 3.10 或以上。先查看 [安装程序](install.py)，再按系统执行一次。

| 系统 | 安装并开启 | 取消默认启用，保留技能 |
| --- | --- | --- |
| Windows | `py -3 install.py` | `py -3 install.py --disable` |
| macOS / Linux | `python3 install.py` | `python3 install.py --disable` |

安装程序仅在本机操作。使用当前用户的 CODEX_HOME（默认 ~/.codex），将技能放到 skills/prompt-runner，向全局 AGENTS.md 追加一段可识别的规则。若非空 AGENTS.override.md 优先生效，则改写该文件并保留原文。修改前会保存原文件副本，路径显示在终端。重复执行不会重复追加。遇到已有自定义规则或不同版本的同名文件会停止，请先人工核对差异。

新开 Codex 聊天，直接输入自然语言即可，默认模式 1，不弹首次菜单。试着输入“切换模式”，应看到三个选项。旧会话可能需要重开。项目规则、禁用设置和模型判断会影响实际行为。[Codex 全局指令说明](https://developers.openai.com/codex/guides/agents-md/)

仅复制技能目录时仍由 Codex 按需匹配。下载 ZIP 本身不会执行安装。取消默认后仍可手动调用；如需完全移除，可在确认目录内没有个人修改后将技能目录移出 skills。

## v2.2 的改进

- 优先满足硬性条件和主要目标，再考虑附加偏好。
- 比较候选时核实能改变结论的信息，区分已知事实、估计和未知情况。
- 对简单任务精简回答，完成后不追加无关问卷。

联网、文件处理和外部操作取决于当前助手的工具与授权。实际表现会随模型和上下文变化，不保证每次自动触发或节省时间。

[MIT 许可证](LICENSE)
