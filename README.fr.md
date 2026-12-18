# Vobot Recorder Skill

[English](README.md) | [简体中文](README.zh-CN.md) | [Español](README.es.md) | [Deutsch](README.de.md) | **Français** | [日本語](README.ja.md)

Travaillez avec vos enregistrements Vobot Recorder depuis des agents IA comme Claude Code et Codex, en langage naturel : transcrire des fichiers audio, rechercher et lire des enregistrements, rédiger des résumés et des comptes rendus de réunion, renommer les intervenants, corriger les transcriptions, exporter et modifier votre carte de visite.

## Démarrage rapide

Envoyez ce message à votre agent IA :

> Installe le skill Vobot Recorder depuis https://github.com/myvobot/vobot-recorder-skills et aide-moi à le configurer.

L'agent installe le skill, puis vous guide pour créer et enregistrer votre clé API. Les étapes qu'il suit figurent ci-dessous, dans [Pour les agents IA](#pour-les-agents-ia).

## Installation manuelle

**Option 1 : npx ([skills.sh](https://skills.sh))**

```bash
npx skills add myvobot/vobot-recorder-skills -g
```

**Option 2 : git**

Clonez ce dépôt dans le dossier de skills de votre agent, dans un dossier nommé `vobot-recorder` :

| Agent | Dossier de skills |
| --- | --- |
| Claude Code | `~/.claude/skills/` |
| Codex, Gemini CLI, GitHub Copilot, OpenCode et les autres agents qui lisent `~/.agents/skills/` | `~/.agents/skills/` |

```bash
git clone https://github.com/myvobot/vobot-recorder-skills.git ~/.claude/skills/vobot-recorder
```

Prérequis : Python 3.8 ou ultérieur (bibliothèque standard uniquement). `ffprobe` (inclus dans FFmpeg) est recommandé pour lire la durée de l'audio.

Pour mettre à jour, exécutez `git pull` dans le dossier du skill, ou relancez la commande `npx skills add`.

## Configurer votre clé API

1. Dans l'application Vobot Recorder, ouvrez **Moi → Clés d'accès pour agents** et créez une clé. La clé complète n'est affichée qu'une seule fois ; copiez-la.
2. Enregistrez la clé sur votre ordinateur. Exécutez cette commande dans un terminal, depuis le dossier où le skill est installé ; la saisie est masquée :

   ```bash
   python3 scripts/vobot_recorder.py login
   ```

   Ou définissez-la comme variable d'environnement :

   ```bash
   export VOBOT_RECORDER_API_KEY=<your key>
   ```

La clé détermine le serveur utilisé (clés commençant par `vukus_` ou `vukcn_`) ; il n'y a donc rien d'autre à configurer.

Traitez la clé comme un mot de passe. Ne la collez pas dans une conversation et ne la partagez pas. En cas de fuite, révoquez-la dans l'application ; une clé révoquée cesse immédiatement de fonctionner.

## Ce que vous pouvez demander

> « Transcris meeting.m4a. Elle est en anglais, avec environ 4 intervenants. »
> « Liste mes enregistrements de la semaine dernière. »
> « Rédige le compte rendu de l'enregistrement intitulé *Revue produit*. »
> « L'intervenant 1 est Alice et l'intervenant 2 est Bob. »
> « Utilise mes enregistrements de cette semaine pour rédiger un rapport hebdomadaire. »
> « Exporte la transcription de l'appel d'hier au format SRT. »

Formats audio pris en charge : mp3, wav, ogg, m4a.

La transcription utilise les minutes de transcription de votre compte, comme dans l'application. La suppression d'un enregistrement ou une nouvelle transcription demandent toujours votre confirmation au préalable.

## Confidentialité

Votre clé API est stockée uniquement sur votre ordinateur (`~/.vobot-recorder/`). Le skill n'accède qu'à vos propres enregistrements et cartes de visite, via la clé que vous avez créée.

## Pour les agents IA

Suivez ces étapes lorsqu'un utilisateur vous demande d'installer ce skill. Exécutez les commandes vous-même ; ne sollicitez l'utilisateur que pour l'étape de la clé API.

1. **Vérifiez Python.** Exécutez `python3 --version` ; la version 3.8 ou ultérieure est requise. S'il est absent, demandez à l'utilisateur d'installer Python 3 et arrêtez-vous.
2. **Choisissez le dossier de skills** de l'agent dans lequel vous vous exécutez : Claude Code utilise `~/.claude/skills` ; Codex, Gemini CLI, GitHub Copilot, OpenCode et les autres agents qui lisent le dossier partagé utilisent `~/.agents/skills`. En cas de doute, installez dans les deux.
3. **Installez** dans un dossier nommé exactement `vobot-recorder` (il doit correspondre au `name` de `SKILL.md`) :

   ```bash
   git clone --depth 1 https://github.com/myvobot/vobot-recorder-skills.git ~/.claude/skills/vobot-recorder
   ```

   Si le dossier existe déjà, exécutez plutôt `git -C <folder> pull`. Sans git, téléchargez `https://github.com/myvobot/vobot-recorder-skills/archive/refs/heads/main.zip` et extrayez son contenu dans le même dossier, de sorte que `SKILL.md` se trouve directement à l'intérieur.
4. **Vérifiez l'installation :** `python3 <folder>/scripts/vobot_recorder.py status`. Sur une installation neuve, la commande renvoie `missing_key` ; c'est normal.
5. **Guidez l'utilisateur pour la clé.** Dites-lui, dans sa langue :
   - d'ouvrir l'application Vobot Recorder, d'aller dans **Moi → Clés d'accès pour agents** et de créer une clé (elle n'est affichée qu'une seule fois) ;
   - d'exécuter `python3 <folder>/scripts/vobot_recorder.py login` dans son propre terminal et d'y coller la clé (la saisie est masquée).

   Demandez-lui de ne pas coller la clé dans la conversation. S'il la colle malgré tout, enregistrez-la avec `login` via l'entrée standard, comme décrit dans `SKILL.md`, et ne la répétez jamais.
6. **Confirmez :** exécutez `status` à nouveau et vérifiez la présence de `"ok": true`. Indiquez ensuite à l'utilisateur que le skill est prêt, donnez-lui deux ou trois exemples de demandes tirés de [Ce que vous pouvez demander](#ce-que-vous-pouvez-demander) et précisez que `ffprobe` (FFmpeg) est nécessaire pour transcrire des fichiers si `ffprobe -version` échoue.
7. La plupart des agents détectent automatiquement les nouveaux skills. Si le skill n'apparaît pas, demandez à l'utilisateur de démarrer une nouvelle session (Claude Code : `/reload-skills`).

À partir de là, suivez `SKILL.md` pour chaque demande.

## Licence

[MIT](LICENSE)
