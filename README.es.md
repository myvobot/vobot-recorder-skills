# Vobot Recorder Skill

[English](README.md) | [简体中文](README.zh-CN.md) | **Español** | [Deutsch](README.de.md) | [Français](README.fr.md) | [日本語](README.ja.md)

Trabaja con tus grabaciones de Vobot Recorder desde agentes de IA como Claude Code y Codex, en lenguaje natural: transcribe archivos de audio, busca y lee grabaciones, redacta resúmenes y actas de reuniones, renombra a los hablantes, corrige transcripciones, exporta y edita tu tarjeta de visita.

## Inicio rápido

Envía este mensaje a tu agente de IA:

> Instala el skill de Vobot Recorder desde https://github.com/myvobot/vobot-recorder-skills y ayúdame a configurarlo.

El agente instala el skill y después te guía para crear y guardar tu API key. Los pasos que sigue están en [Para agentes de IA](#para-agentes-de-ia), más abajo.

## Instalación manual

**Opción 1: npx ([skills.sh](https://skills.sh))**

```bash
npx skills add myvobot/vobot-recorder-skills -g
```

**Opción 2: git**

Clona este repositorio en la carpeta de skills de tu agente, en una carpeta llamada `vobot-recorder`:

| Agente | Carpeta de skills |
| --- | --- |
| Claude Code | `~/.claude/skills/` |
| Codex, Gemini CLI, GitHub Copilot, OpenCode y otros agentes que leen `~/.agents/skills/` | `~/.agents/skills/` |

```bash
git clone https://github.com/myvobot/vobot-recorder-skills.git ~/.claude/skills/vobot-recorder
```

Requisitos: Python 3.8 o posterior (solo biblioteca estándar). Se recomienda `ffprobe` (de FFmpeg) para leer la duración del audio.

Para actualizar, ejecuta `git pull` en la carpeta del skill o vuelve a ejecutar el comando `npx skills add`.

## Configura tu API key

1. En la app Vobot Recorder, abre **Yo → Claves de acceso para agentes** y crea una clave. La clave completa se muestra una sola vez; cópiala.
2. Guarda la clave en tu ordenador. Ejecuta esto en una terminal, desde la carpeta donde está instalado el skill; lo que escribas no se muestra:

   ```bash
   python3 scripts/vobot_recorder.py login
   ```

   O defínela como variable de entorno:

   ```bash
   export VOBOT_RECORDER_API_KEY=<your key>
   ```

La clave determina qué servidor se usa (las claves que empiezan por `vukus_` o `vukcn_`), así que no hay nada más que configurar.

Trata la clave como una contraseña. No la pegues en chats ni la compartas. Si se filtra, revócala en la app; una clave revocada deja de funcionar de inmediato.

## Qué puedes pedir

> "Transcribe meeting.m4a. Está en inglés, con unos 4 hablantes."
> "Lista mis grabaciones de la semana pasada."
> "Redacta el acta de la grabación titulada *Revisión de producto*."
> "El hablante 1 es Alice y el hablante 2 es Bob."
> "Usa mis grabaciones de esta semana para redactar un informe semanal."
> "Exporta la transcripción de la llamada de ayer en formato SRT."

Formatos de audio compatibles: mp3, wav, ogg, m4a.

La transcripción consume los minutos de transcripción de tu cuenta, igual que en la app. Antes de eliminar una grabación o de transcribirla de nuevo, siempre se te pide confirmación.

## Privacidad

Tu API key se guarda únicamente en tu ordenador (`~/.vobot-recorder/`). El skill solo accede a tus propias grabaciones y tarjetas de visita, mediante la clave que creaste.

## Para agentes de IA

Sigue estos pasos cuando un usuario te pida instalar este skill. Ejecuta los comandos tú mismo; pide algo al usuario solo en el paso de la API key.

1. **Comprueba Python.** Ejecuta `python3 --version`; se requiere la versión 3.8 o posterior. Si no está instalado, indica al usuario que instale Python 3 y detente.
2. **Elige la carpeta de skills** del agente en el que te ejecutas: Claude Code usa `~/.claude/skills`; Codex, Gemini CLI, GitHub Copilot, OpenCode y otros agentes que leen la carpeta compartida usan `~/.agents/skills`. Si no estás seguro, instala en ambas.
3. **Instala** en una carpeta llamada exactamente `vobot-recorder` (debe coincidir con el `name` de `SKILL.md`):

   ```bash
   git clone --depth 1 https://github.com/myvobot/vobot-recorder-skills.git ~/.claude/skills/vobot-recorder
   ```

   Si la carpeta ya existe, ejecuta `git -C <folder> pull` en su lugar. Sin git, descarga `https://github.com/myvobot/vobot-recorder-skills/archive/refs/heads/main.zip` y extrae su contenido en la misma carpeta, de modo que `SKILL.md` quede directamente dentro de ella.
4. **Comprueba la instalación:** `python3 <folder>/scripts/vobot_recorder.py status`. En una instalación nueva devuelve `missing_key`; es lo esperado.
5. **Guía al usuario con la clave.** Indícale, en su idioma:
   - abrir la app Vobot Recorder, ir a **Yo → Claves de acceso para agentes** y crear una clave (se muestra una sola vez);
   - ejecutar `python3 <folder>/scripts/vobot_recorder.py login` en su propia terminal y pegar allí la clave (lo que escribe no se muestra).

   Pídele que no pegue la clave en el chat. Si la pega de todos modos, guárdala con `login` mediante la entrada estándar, como se describe en `SKILL.md`, y no la repitas nunca.
6. **Confirma:** ejecuta `status` de nuevo y comprueba que aparezca `"ok": true`. Después indica al usuario que el skill está listo, dale dos o tres ejemplos de [Qué puedes pedir](#qué-puedes-pedir) y menciona que se necesita `ffprobe` (FFmpeg) para transcribir archivos si `ffprobe -version` falla.
7. La mayoría de los agentes detectan los skills nuevos automáticamente. Si el skill no aparece, indica al usuario que inicie una sesión nueva (Claude Code: `/reload-skills`).

A partir de ahí, sigue `SKILL.md` en cada petición.

## Licencia

[MIT](LICENSE)
