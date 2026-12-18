# Public API reference

Use `scripts/vobot_recorder.py` for all operations. Call the API directly only when the script does not cover something.

- CN: `https://api-cn.vobot.com.cn/open/v1`, key prefix `vukcn_`
- US: `https://api-us.vobot.net:20183/open/v1`, key prefix `vukus_`
- Auth: `Authorization: Bearer <key>`. The two nodes do not share data; a key works only on its own node.
- Requests and responses are JSON, times are ISO 8601 UTC, and durations are in milliseconds. Lists return `{ "data": [...], "next_cursor": ... }`.
- Errors return `{ "error": { "code", "message", "details" } }`.

## Endpoints

| Method and path | Purpose |
|---|---|
| `POST /uploads` | Get direct-upload credentials. With `method=POST`, send a multipart form to `host`; with `method=PUT`, send a PUT to `upload_url` with `headers` |
| `POST /tasks` | Create a transcription task: `object_key` and `duration_ms` required; `title`, `language`, `distinguish_speaker`, `max_speakers` optional. `max_speakers` defaults to 10; 1 means no speaker separation. Supports `Idempotency-Key` |
| `GET /tasks` | List tasks: `q` (titles only), `status`, `created_after`, `created_before`, `updated_since`, `limit` (max 50), `cursor` |
| `GET /tasks/{id}` | Read a task; poll no more often than every 15 seconds |
| `PATCH /tasks/{id}` | Change `title`, `speaker_names`, `phrases` (`phrases` requires `transcript_version`) |
| `DELETE /tasks/{id}` | Delete the task record, summaries and knowledge-base index; returns 204. Audio objects and note images are kept |
| `POST /tasks/{id}/retranscribe` | Transcribe again; optional `language`, `distinguish_speaker`, `max_speakers` |
| `GET /tasks/{id}/transcript` | `format=text|json`, `from_ms`, `to_ms`, `offset`, `limit` (max 2000) |
| `GET /tasks/{id}/notes` | Recording notes: `time_ms`, `text`, `images[].url` |
| `GET /tasks/{id}/summary` | Primary summary |
| `GET` / `POST /tasks/{id}/summaries` | List summaries; create one: `content`, `request_id` |
| `GET` / `PATCH` / `DELETE /tasks/{id}/summaries/{summary_id}` | Read, update (`content`, `expected_version`), delete (`expected_version`) |
| `GET` / `PUT /tasks/{id}/golden-moments` | Read or replace `items`: `start_time`, `end_time`, `text`, `comment` |
| `GET` / `PUT /tasks/{id}/outline` | Read or replace `items`: `title`, `start_time`, `end_time`, `points` |
| `GET /cards`, `GET` / `PATCH /cards/{sn}` | List, read, update or create business cards. `PATCH` accepts `expected_updated_at` |
| `PUT` / `DELETE /cards/{sn}/avatar`, `/cards/{sn}/wechat-qr` | Upload or clear an image. The upload body is the raw image bytes |

## Limits

| Item | Limit |
|---|---|
| Per key | 60 requests/minute, 5000/day |
| Task creation plus retranscription | 50/day per user |
| Tasks in progress | 3 per user |
| Changing `phrases` of one task | Once per minute |
| Card image uploads | 20/hour per user, 10 MB each, JPEG, PNG, WebP |
| Audio | `max_bytes` returned by `POST /uploads` |
| Golden moments | 10 items; `text` and `comment` 2000 characters each |
| Outline | 12 sections, 6 points each, 2000 characters per item |
| Summary | 512 KiB |
| Title | 100 characters; speaker name 50 characters |

## Business card fields

`name` 40 characters; `title`, `company` 100 each; `phone` in the form `+86 13800138000`; `email` 254; `address`, `bio` 200 each;
`website_url`, `linkedin_url`, `instagram_url`, `facebook_url`, `personal_url` 500 each, and must be full http or https URLs. An empty string clears the field.

## Transcription languages

`af-ZA`, `am-ET`, `ar-AE`, `ar-BH`, `ar-DZ`, `ar-EG`, `ar-IL`, `ar-IQ`, `ar-JO`, `ar-KW`, `ar-LB`, `ar-LY`, `ar-MA`, `ar-OM`, `ar-PS`, `ar-QA`, `ar-SA`, `ar-SY`, `ar-TN`, `ar-YE`, `as-IN`, `az-AZ`, `bg-BG`, `bn-IN`, `bs-BA`, `ca-ES`, `cs-CZ`, `cy-GB`, `da-DK`, `de-AT`, `de-CH`, `de-DE`, `el-GR`, `en-AU`, `en-CA`, `en-GB`, `en-GH`, `en-HK`, `en-IE`, `en-IN`, `en-KE`, `en-NG`, `en-NZ`, `en-PH`, `en-SG`, `en-TZ`, `en-US`, `en-ZA`, `es-AR`, `es-BO`, `es-CL`, `es-CO`, `es-CR`, `es-CU`, `es-DO`, `es-EC`, `es-ES`, `es-GQ`, `es-GT`, `es-HN`, `es-MX`, `es-NI`, `es-PA`, `es-PE`, `es-PR`, `es-PY`, `es-SV`, `es-US`, `es-UY`, `es-VE`, `et-EE`, `eu-ES`, `fa-IR`, `fi-FI`, `fil-PH`, `fr-BE`, `fr-CA`, `fr-CH`, `fr-FR`, `ga-IE`, `gl-ES`, `gu-IN`, `he-IL`, `hi-IN`, `hr-HR`, `hu-HU`, `hy-AM`, `id-ID`, `is-IS`, `it-CH`, `it-IT`, `ja-JP`, `jv-ID`, `ka-GE`, `kk-KZ`, `km-KH`, `kn-IN`, `ko-KR`, `lo-LA`, `lt-LT`, `lv-LV`, `mk-MK`, `ml-IN`, `mn-MN`, `mr-IN`, `ms-MY`, `mt-MT`, `my-MM`, `nb-NO`, `ne-NP`, `nl-BE`, `nl-NL`, `or-IN`, `pa-IN`, `pl-PL`, `ps-AF`, `pt-BR`, `pt-PT`, `ro-RO`, `ru-RU`, `si-LK`, `sk-SK`, `sl-SI`, `so-SO`, `sq-AL`, `sr-RS`, `sv-SE`, `sw-KE`, `sw-TZ`, `ta-IN`, `te-IN`, `th-TH`, `tr-TR`, `uk-UA`, `ur-IN`, `uz-UZ`, `vi-VN`, `wuu-CN`, `yue-CN`, `zh-CN`, `zh-CN-shandong`, `zh-CN-sichuan`, `zh-HK`, `zh-TW`, `zu-ZA`
