# Vobot Recorder Skill

[English](README.md) | [简体中文](README.zh-CN.md) | [Español](README.es.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | **日本語**

Claude Code や Codex などの AI エージェントから、Vobot Recorder の録音を自然な言葉で扱えます。音声ファイルの文字起こし、録音の検索と閲覧、要約や議事録の作成、話者名の変更、文字起こしの修正、エクスポート、名刺の編集ができます。

## クイックスタート

次のメッセージを AI エージェントに送ってください。

> https://github.com/myvobot/vobot-recorder-skills から Vobot Recorder スキルをインストールして、セットアップを手伝ってください。

エージェントがスキルをインストールし、続けて API キーの作成と保存を案内します。エージェントが従う手順は、下の [AIエージェント向け](#aiエージェント向け) にあります。

## 手動でインストールする

**方法 1: npx（[skills.sh](https://skills.sh)）**

```bash
npx skills add myvobot/vobot-recorder-skills -g
```

**方法 2: git**

このリポジトリを、エージェントのスキルフォルダ内の `vobot-recorder` というフォルダにクローンします。

| エージェント | スキルフォルダ |
| --- | --- |
| Claude Code | `~/.claude/skills/` |
| Codex、Gemini CLI、GitHub Copilot、OpenCode など `~/.agents/skills/` を読み込むエージェント | `~/.agents/skills/` |

```bash
git clone https://github.com/myvobot/vobot-recorder-skills.git ~/.claude/skills/vobot-recorder
```

動作環境: Python 3.8 以降（標準ライブラリのみ）。音声の長さを取得するため、`ffprobe`（FFmpeg に含まれます）の利用を推奨します。

更新するには、スキルフォルダで `git pull` を実行するか、`npx skills add` コマンドをもう一度実行してください。

## API キーを設定する

1. Vobot Recorder アプリで **マイページ → AI ツール用アクセスキー** を開き、キーを作成します。キーの全文は一度しか表示されないので、必ずコピーしてください。
2. キーをお使いのコンピュータに保存します。インストール済みのスキルフォルダでターミナルから次を実行してください。入力内容は表示されません。

   ```bash
   python3 scripts/vobot_recorder.py login
   ```

   または、環境変数として設定します。

   ```bash
   export VOBOT_RECORDER_API_KEY=<your key>
   ```

接続先のサーバーはキーで決まるため（キーは `vukus_` または `vukcn_` で始まります）、ほかに設定は不要です。

キーはパスワードと同じように扱ってください。チャットに貼り付けたり、他の人と共有したりしないでください。漏えいした場合はアプリで無効化してください。無効化したキーはすぐに使えなくなります。

## できること

> 「meeting.m4a を文字起こしして。英語で、話者は 4 人くらい。」
> 「先週の録音を一覧にして。」
> 「『プロダクトレビュー』という録音の議事録を書いて。」
> 「話者 1 は Alice、話者 2 は Bob です。」
> 「今週の録音をもとに週報の下書きを作って。」
> 「昨日の通話の文字起こしを SRT でエクスポートして。」

対応する音声形式: mp3、wav、ogg、m4a。

文字起こしには、アプリと同じくアカウントの文字起こし時間が消費されます。録音の削除や再文字起こしの前には、必ず確認が入ります。

## プライバシー

API キーはお使いのコンピュータ（`~/.vobot-recorder/`）にのみ保存されます。スキルは、作成したキーを通じて、ご自身の録音と名刺にのみアクセスします。

## AIエージェント向け

ユーザーからこのスキルのインストールを頼まれたら、次の手順に従ってください。コマンドは自分で実行し、ユーザーに依頼するのは API キーの手順だけにします。

1. **Python を確認する。** `python3 --version` を実行します。3.8 以降が必要です。見つからない場合は、Python 3 をインストールするようユーザーに伝えて、処理を止めてください。
2. **スキルフォルダを選ぶ。** 自分が動作しているエージェントに合わせます。Claude Code は `~/.claude/skills`、Codex、Gemini CLI、GitHub Copilot、OpenCode など共有フォルダを読み込むエージェントは `~/.agents/skills` です。判断できない場合は両方にインストールします。
3. **インストールする。** フォルダ名は必ず `vobot-recorder` にします（`SKILL.md` の `name` と一致している必要があります）。

   ```bash
   git clone --depth 1 https://github.com/myvobot/vobot-recorder-skills.git ~/.claude/skills/vobot-recorder
   ```

   フォルダがすでにある場合は、代わりに `git -C <folder> pull` を実行します。git がない場合は、`https://github.com/myvobot/vobot-recorder-skills/archive/refs/heads/main.zip` をダウンロードし、`SKILL.md` がフォルダ直下に来るように、中身を同じフォルダへ展開します。
4. **インストールを確認する。** `python3 <folder>/scripts/vobot_recorder.py status` を実行します。新規インストールでは `missing_key` が返りますが、想定どおりの動作です。
5. **キーの設定を案内する。** ユーザーの言語で次のように伝えてください。
   - Vobot Recorder アプリを開き、**マイページ → AI ツール用アクセスキー** でキーを作成する（表示されるのは一度だけ）。
   - 自分のターミナルで `python3 <folder>/scripts/vobot_recorder.py login` を実行し、そこにキーを貼り付ける（入力内容は表示されません）。

   キーをチャットに貼り付けないよう依頼してください。それでも貼り付けられた場合は、`SKILL.md` の説明に従って標準入力経由で `login` を使って保存し、キーを繰り返し書き出さないでください。
6. **動作を確認する。** もう一度 `status` を実行し、`"ok": true` が返ることを確認します。そのうえで、スキルの準備ができたことをユーザーに伝え、[できること](#できること) から 2〜3 件の依頼例を示します。`ffprobe -version` が失敗する場合は、ファイルの文字起こしに `ffprobe`（FFmpeg）が必要であることも伝えてください。
7. ほとんどのエージェントは新しいスキルを自動的に認識します。スキルが表示されない場合は、新しいセッションを開始するようユーザーに伝えてください（Claude Code: `/reload-skills`）。

以降は、すべての依頼で `SKILL.md` に従ってください。

## ライセンス

[MIT](LICENSE)
