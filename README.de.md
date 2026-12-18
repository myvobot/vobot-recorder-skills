# Vobot Recorder Skill

[English](README.md) | [简体中文](README.zh-CN.md) | [Español](README.es.md) | **Deutsch** | [Français](README.fr.md) | [日本語](README.ja.md)

Arbeite mit deinen Vobot-Recorder-Aufnahmen aus KI-Agenten wie Claude Code und Codex heraus, in natürlicher Sprache: Audiodateien transkribieren, Aufnahmen suchen und lesen, Zusammenfassungen und Besprechungsprotokolle schreiben, Sprecher umbenennen, Transkripte korrigieren, exportieren und deine Visitenkarte bearbeiten.

## Schnellstart

Gib deinem KI-Agenten diese Nachricht:

> Installiere den Vobot-Recorder-Skill von https://github.com/myvobot/vobot-recorder-skills und hilf mir bei der Einrichtung.

Der Agent installiert den Skill und führt dich anschließend durch das Erstellen und Speichern deines API-Keys. Die Schritte, denen er folgt, stehen unten unter [Für KI-Agenten](#für-ki-agenten).

## Manuell installieren

**Option 1: npx ([skills.sh](https://skills.sh))**

```bash
npx skills add myvobot/vobot-recorder-skills -g
```

**Option 2: git**

Klone dieses Repository in den Skills-Ordner deines Agenten, in einen Ordner namens `vobot-recorder`:

| Agent | Skills-Ordner |
| --- | --- |
| Claude Code | `~/.claude/skills/` |
| Codex, Gemini CLI, GitHub Copilot, OpenCode und andere Agenten, die `~/.agents/skills/` lesen | `~/.agents/skills/` |

```bash
git clone https://github.com/myvobot/vobot-recorder-skills.git ~/.claude/skills/vobot-recorder
```

Voraussetzungen: Python 3.8 oder neuer (nur Standardbibliothek). `ffprobe` (aus FFmpeg) wird empfohlen, um die Audiodauer zu ermitteln.

Zum Aktualisieren führst du `git pull` im Skill-Ordner aus oder startest den Befehl `npx skills add` erneut.

## API-Key einrichten

1. Öffne in der Vobot-Recorder-App **Profil → Agent-Zugriffsschlüssel** und erstelle einen Key. Der vollständige Key wird nur einmal angezeigt; kopiere ihn.
2. Speichere den Key auf deinem Computer. Führe dies in einem Terminal im installierten Skill-Ordner aus; die Eingabe wird nicht angezeigt:

   ```bash
   python3 scripts/vobot_recorder.py login
   ```

   Oder setze ihn als Umgebungsvariable:

   ```bash
   export VOBOT_RECORDER_API_KEY=<your key>
   ```

Der Key bestimmt, welcher Server verwendet wird (Keys, die mit `vukus_` oder `vukcn_` beginnen), daher ist sonst nichts zu konfigurieren.

Behandle den Key wie ein Passwort. Füge ihn nicht in Chats ein und gib ihn nicht weiter. Falls er offengelegt wurde, widerrufe ihn in der App; ein widerrufener Key funktioniert sofort nicht mehr.

## Was du fragen kannst

> "Transkribiere meeting.m4a. Sie ist auf Englisch, mit etwa 4 Sprechern."
> "Liste meine Aufnahmen von letzter Woche auf."
> "Schreibe ein Besprechungsprotokoll für die Aufnahme mit dem Titel *Produkt-Review*."
> "Sprecher 1 ist Alice und Sprecher 2 ist Bob."
> "Erstelle aus meinen Aufnahmen dieser Woche den Entwurf eines Wochenberichts."
> "Exportiere das Transkript des gestrigen Anrufs als SRT."

Unterstützte Audioformate: mp3, wav, ogg, m4a.

Die Transkription verbraucht die Transkriptionsminuten deines Kontos, genau wie in der App. Vor dem Löschen einer Aufnahme oder einer erneuten Transkription wird immer zuerst deine Bestätigung eingeholt.

## Datenschutz

Dein API-Key wird nur auf deinem Computer gespeichert (`~/.vobot-recorder/`). Der Skill greift über den von dir erstellten Key ausschließlich auf deine eigenen Aufnahmen und Visitenkarten zu.

## Für KI-Agenten

Befolge diese Schritte, wenn ein Nutzer dich bittet, diesen Skill zu installieren. Führe die Befehle selbst aus; frage den Nutzer nur beim Schritt mit dem API-Key.

1. **Python prüfen.** Führe `python3 --version` aus; erforderlich ist 3.8 oder neuer. Fehlt Python, bitte den Nutzer, Python 3 zu installieren, und brich ab.
2. **Skills-Ordner wählen** für den Agenten, in dem du läuft: Claude Code verwendet `~/.claude/skills`; Codex, Gemini CLI, GitHub Copilot, OpenCode und andere Agenten, die den gemeinsamen Ordner lesen, verwenden `~/.agents/skills`. Im Zweifel in beide installieren.
3. **Installieren** in einen Ordner mit genau dem Namen `vobot-recorder` (er muss mit dem `name` in `SKILL.md` übereinstimmen):

   ```bash
   git clone --depth 1 https://github.com/myvobot/vobot-recorder-skills.git ~/.claude/skills/vobot-recorder
   ```

   Existiert der Ordner bereits, führe stattdessen `git -C <folder> pull` aus. Ohne git lädst du `https://github.com/myvobot/vobot-recorder-skills/archive/refs/heads/main.zip` herunter und entpackst den Inhalt in denselben Ordner, sodass `SKILL.md` direkt darin liegt.
4. **Installation prüfen:** `python3 <folder>/scripts/vobot_recorder.py status`. Bei einer Neuinstallation wird `missing_key` zurückgegeben; das ist zu erwarten.
5. **Den Nutzer durch die Key-Einrichtung führen.** Sage ihm in seiner Sprache:
   - die Vobot-Recorder-App öffnen, zu **Profil → Agent-Zugriffsschlüssel** gehen und einen Key erstellen (er wird nur einmal angezeigt);
   - `python3 <folder>/scripts/vobot_recorder.py login` im eigenen Terminal ausführen und den Key dort einfügen (die Eingabe wird nicht angezeigt).

   Bitte ihn, den Key nicht in den Chat einzufügen. Falls er ihn trotzdem einfügt, speichere ihn wie in `SKILL.md` beschrieben mit `login` über die Standardeingabe und wiederhole ihn niemals.
6. **Bestätigen:** Führe `status` erneut aus und prüfe auf `"ok": true`. Teile dem Nutzer dann mit, dass der Skill bereit ist, nenne zwei oder drei Beispielanfragen aus [Was du fragen kannst](#was-du-fragen-kannst) und weise darauf hin, dass für das Transkribieren von Dateien `ffprobe` (FFmpeg) benötigt wird, falls `ffprobe -version` fehlschlägt.
7. Die meisten Agenten erkennen neue Skills automatisch. Wenn der Skill nicht erscheint, sage dem Nutzer, er solle eine neue Sitzung starten (Claude Code: `/reload-skills`).

Ab dann richtest du dich bei jeder Anfrage nach `SKILL.md`.

## Lizenz

[MIT](LICENSE)
