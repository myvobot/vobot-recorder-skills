# Vobot Recorder Skill

**English** | [简体中文](README.zh-CN.md) | [Español](README.es.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | [日本語](README.ja.md)

Work with your Vobot Recorder recordings from AI agents such as Claude Code and Codex, in plain language: transcribe audio files, find and read recordings, write summaries and meeting notes, rename speakers, fix transcripts, export, and edit your business card.

## Quick start

Give your AI agent this message:

> Install the Vobot Recorder skill from https://github.com/myvobot/vobot-recorder-skills and help me set it up.

The agent installs the skill and then walks you through creating and saving your API key. The steps it follows are in [For AI agents](#for-ai-agents) below.

## Install manually

**Option 1: npx ([skills.sh](https://skills.sh))**

```bash
npx skills add myvobot/vobot-recorder-skills -g
```

**Option 2: git**

Clone this repository into your agent's skills folder, in a folder named `vobot-recorder`:

| Agent | Skills folder |
| --- | --- |
| Claude Code | `~/.claude/skills/` |
| Codex, Gemini CLI, GitHub Copilot, OpenCode and other agents that read `~/.agents/skills/` | `~/.agents/skills/` |

```bash
git clone https://github.com/myvobot/vobot-recorder-skills.git ~/.claude/skills/vobot-recorder
```

Requirements: Python 3.8 or later (standard library only). `ffprobe` (from FFmpeg) is recommended for reading audio duration.

To update, run `git pull` in the skill folder, or run the `npx skills add` command again.

## Set up your API key

1. In the Vobot Recorder app, open **Me → Agent Access Keys** and create a key. The full key is shown only once; copy it.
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

Your API key is stored only on your computer (`~/.vobot-recorder/`). The skill reaches only your own recordings and business cards, through the key you created.

## For AI agents

Follow these steps when a user asks you to install this skill. Run the commands yourself; ask the user only for the API key step.

1. **Check Python.** Run `python3 --version`; 3.8 or later is required. If it is missing, tell the user to install Python 3 and stop.
2. **Pick the skills folder** for the agent you are running in: Claude Code uses `~/.claude/skills`; Codex, Gemini CLI, GitHub Copilot, OpenCode and other agents that read the shared folder use `~/.agents/skills`. If unsure, install to both.
3. **Install** into a folder named exactly `vobot-recorder` (it must match the `name` in `SKILL.md`):

   ```bash
   git clone --depth 1 https://github.com/myvobot/vobot-recorder-skills.git ~/.claude/skills/vobot-recorder
   ```

   If the folder already exists, run `git -C <folder> pull` instead. Without git, download `https://github.com/myvobot/vobot-recorder-skills/archive/refs/heads/main.zip` and extract its contents into the same folder, so that `SKILL.md` sits directly inside it.
4. **Check the install:** `python3 <folder>/scripts/vobot_recorder.py status`. On a new install it returns `missing_key`; that is expected.
5. **Guide the user through the key.** Tell them, in their language:
   - open the Vobot Recorder app, go to **Me → Agent Access Keys**, and create a key (it is shown only once);
   - run `python3 <folder>/scripts/vobot_recorder.py login` in their own terminal and paste the key there (the input is hidden).

   Ask them not to paste the key into the chat. If they paste it anyway, save it with `login` through standard input as described in `SKILL.md`, and never repeat it.
6. **Confirm:** run `status` again and check for `"ok": true`. Then tell the user the skill is ready, give two or three example requests from [What you can ask](#what-you-can-ask), and mention that `ffprobe` (FFmpeg) is needed for transcribing files if `ffprobe -version` fails.
7. Most agents pick up new skills automatically. If the skill does not show up, tell the user to start a new session (Claude Code: `/reload-skills`).

From then on, follow `SKILL.md` for every request.

## License

[MIT](LICENSE)
