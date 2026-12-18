# Vobot Recorder Skill

[English](README.md) | **简体中文** | [Español](README.es.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | [日本語](README.ja.md)

在 Claude Code、Codex 等 AI 智能体中，用自然语言处理你的 Vobot Recorder 录音：转写音频文件、查找和阅读录音、撰写摘要和会议纪要、重命名说话人、修正转写文本、导出，以及编辑你的名片。

## 快速开始

把下面这段话发给你的 AI 智能体：

> 请从 https://github.com/myvobot/vobot-recorder-skills 安装 Vobot Recorder skill，并帮我完成设置。

智能体会先安装该 skill，再带你创建并保存 API key。它遵循的步骤见下方的[面向 AI 智能体](#面向-ai-智能体)。

## 手动安装

**方式一：npx（[skills.sh](https://skills.sh)）**

```bash
npx skills add myvobot/vobot-recorder-skills -g
```

**方式二：git**

把本仓库克隆到智能体的 skills 文件夹中，文件夹命名为 `vobot-recorder`：

| 智能体 | Skills 文件夹 |
| --- | --- |
| Claude Code | `~/.claude/skills/` |
| Codex、Gemini CLI、GitHub Copilot、OpenCode 以及其他读取 `~/.agents/skills/` 的智能体 | `~/.agents/skills/` |

```bash
git clone https://github.com/myvobot/vobot-recorder-skills.git ~/.claude/skills/vobot-recorder
```

运行要求：Python 3.8 或更高版本（仅使用标准库）。建议安装 `ffprobe`（FFmpeg 自带），用于读取音频时长。

更新时，在 skill 文件夹中运行 `git pull`，或重新运行 `npx skills add` 命令。

## 设置 API key

1. 在 Vobot Recorder 应用中打开 **我的 → AI 工具访问 Key** 并创建一个 key。完整的 key 只显示一次，请复制保存。
2. 把 key 保存到你的电脑上。在已安装的 skill 文件夹中，于终端运行下面的命令；输入内容不会显示：

   ```bash
   python3 scripts/vobot_recorder.py login
   ```

   或者将它设置为环境变量：

   ```bash
   export VOBOT_RECORDER_API_KEY=<your key>
   ```

key 决定使用哪个服务器（以 `vukus_` 或 `vukcn_` 开头的 key），因此无需其他配置。

请像对待密码一样对待 key，不要粘贴到聊天中，也不要分享给他人。如果泄露，请在应用中吊销它；吊销后的 key 会立即失效。

## 你可以这样问

> "转写 meeting.m4a，英语，大约 4 位说话人。"
> "列出我上周的录音。"
> "为标题为 *产品评审* 的录音写会议纪要。"
> "说话人 1 是 Alice，说话人 2 是 Bob。"
> "根据我本周的录音起草一份周报。"
> "把昨天通话的转写文本导出为 SRT。"

支持的音频格式：mp3、wav、ogg、m4a。

转写会消耗你账号的转写时长，与应用内一致。删除录音或重新转写之前，一定会先征求你的确认。

## 隐私

你的 API key 只保存在你的电脑上（`~/.vobot-recorder/`）。该 skill 只能通过你创建的 key 访问你自己的录音和名片。

## 面向 AI 智能体

当用户要求你安装本 skill 时，请按以下步骤操作。命令由你自己运行；只有 API key 这一步需要用户参与。

1. **检查 Python。** 运行 `python3 --version`，需要 3.8 或更高版本。如果没有安装，请告诉用户安装 Python 3 并停止。
2. **选择 skills 文件夹**，对应你所运行的智能体：Claude Code 使用 `~/.claude/skills`；Codex、Gemini CLI、GitHub Copilot、OpenCode 以及其他读取共享文件夹的智能体使用 `~/.agents/skills`。不确定时，两处都安装。
3. **安装**到名称严格为 `vobot-recorder` 的文件夹中（必须与 `SKILL.md` 里的 `name` 一致）：

   ```bash
   git clone --depth 1 https://github.com/myvobot/vobot-recorder-skills.git ~/.claude/skills/vobot-recorder
   ```

   如果该文件夹已存在，改为运行 `git -C <folder> pull`。没有 git 时，下载 `https://github.com/myvobot/vobot-recorder-skills/archive/refs/heads/main.zip`，并将其内容解压到同一个文件夹，使 `SKILL.md` 直接位于该文件夹内。
4. **检查安装：** `python3 <folder>/scripts/vobot_recorder.py status`。全新安装时会返回 `missing_key`，这是正常的。
5. **引导用户设置 key。** 用用户的语言告诉他们：
   - 打开 Vobot Recorder 应用，进入 **我的 → AI 工具访问 Key**，创建一个 key（只显示一次）；
   - 在他们自己的终端中运行 `python3 <folder>/scripts/vobot_recorder.py login`，并在其中粘贴 key（输入内容不会显示）。

   请他们不要把 key 粘贴到聊天里。如果他们还是粘贴了，按 `SKILL.md` 中的说明，通过标准输入用 `login` 保存，并且不要复述这个 key。
6. **确认：** 再次运行 `status`，检查是否有 `"ok": true`。然后告诉用户 skill 已就绪，从[你可以这样问](#你可以这样问)中给出两三个示例请求；如果 `ffprobe -version` 运行失败，说明转写文件需要安装 `ffprobe`（FFmpeg）。
7. 大多数智能体会自动识别新 skill。如果 skill 没有出现，请用户开启新会话（Claude Code：`/reload-skills`）。

此后，处理每个请求都请遵循 `SKILL.md`。

## 许可证

[MIT](LICENSE)
