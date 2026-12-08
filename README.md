# Vobot Recorder Skill

Work with your Vobot Recorder recordings from AI tools such as Claude Code and Codex, in plain language: transcribe audio files, find and read recordings, write summaries and meeting notes, rename speakers, fix transcripts, export, and edit your business card.

> **Status:** the skill is being prepared for release. The install commands below will work once it is published to this repository.

[中文说明](#中文说明)

## Install

**Option 1: npx ([skills.sh](https://skills.sh))**

```bash
npx skills add myvobot/vobot-recorder-skills
```

**Option 2: manual**

Clone this repository into your tool's skills folder:

| Tool | Skills folder |
| --- | --- |
| Claude Code | `~/.claude/skills/` |
| Codex | `~/.agents/skills/` |

```bash
git clone https://github.com/myvobot/vobot-recorder-skills.git ~/.claude/skills/vobot-recorder
```

Requirements: Python 3.8 or later (standard library only). `ffprobe` (from FFmpeg) is recommended for reading audio duration.

## Set up your API key

1. In the Vobot Recorder app, open **Me → API Key** and create a key. The full key is shown only once; copy it.
2. Save the key on your computer. Run this in a terminal from the installed skill folder; the input is hidden:

   ```bash
   python3 scripts/vobot_recorder.py login
   ```

   Or set it as an environment variable:

   ```bash
   export VOBOT_RECORDER_API_KEY=<your key>
   ```

The key decides which server is used (keys starting with `vukus_` or `vukcn_`), so there is nothing else to configure.

Treat the key like a password. Do not paste it into chats or share it. If it leaks, revoke it in the app; a revoked key stops working immediately.

## What you can ask

> "Transcribe meeting.m4a. It's in English, about 4 speakers."
> "List my recordings from last week."
> "Write meeting notes for the recording titled *Product review*."
> "Speaker 1 is Alice and speaker 2 is Bob."
> "Use my recordings from this week to draft a weekly report."
> "Export the transcript of yesterday's call as SRT."

Supported audio formats: mp3, wav, ogg, m4a.

Transcription uses your account's transcription minutes, the same as in the app. Deleting a recording or transcribing it again always asks for your confirmation first.

## Privacy

Your API key is stored only on your computer. The skill reaches only your own recordings and business cards, through the key you created.

## License

See [LICENSE](LICENSE).

---

## 中文说明

在 Claude Code、Codex 等 AI 工具里用自然语言操作你的 Vobot Recorder 录音：转写音频文件、查找和阅读录音、写总结和会议纪要、给说话人命名、修改转写、导出，以及编辑电子名片。

> **状态：** Skill 正在准备发布，发布到本仓库后下面的安装命令即可使用。

### 安装

```bash
npx skills add myvobot/vobot-recorder-skills
```

或手动克隆到工具的 skills 目录：Claude Code 是 `~/.claude/skills/`，Codex 是 `~/.agents/skills/`。

需要 Python 3.8 及以上（只用标准库）；建议安装 FFmpeg 的 `ffprobe`，用来读取音频时长。

### 配置 API Key

1. 在 Vobot Recorder App「我的 → API Key」里创建 Key。完整 Key 只显示一次，请复制保存。
2. 在终端进入已安装的 Skill 目录，运行 `python3 scripts/vobot_recorder.py login` 保存 Key，输入时不显示；也可以设置环境变量 `VOBOT_RECORDER_API_KEY`。

Key 决定连接哪个服务器（`vukcn_` 或 `vukus_` 开头），无需其他配置。Key 等同密码，不要发到聊天里或交给他人；泄露后在 App 里撤销，撤销后立即失效。

### 可以这样说

> 「把 meeting.m4a 转写一下，中文，大概 4 个人。」
> 「列一下我上周的录音。」
> 「给标题是《产品评审》的录音写一份会议纪要。」
> 「用这周的录音帮我写周报。」

支持 mp3、wav、ogg、m4a。转写消耗账号的转写分钟数，与 App 相同。删除录音、重新转写前都会先向你确认。
