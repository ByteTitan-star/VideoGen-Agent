<h1 align="center">🎬 VideoGen-Agent</h1>

<p align="center">
  <a href="https://github.com/ByteTitan-star/VideoGen-Agent/releases/tag/v1.0.1"><img src="https://img.shields.io/badge/VideoGen-v1.0.1-0ea5e9" alt="VideoGen-Agent v1.0.1" /></a>
  <img src="https://img.shields.io/badge/python-3.11+-3776AB" alt="Python 3.11+" />
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-yellow.svg" alt="License: MIT" /></a>
  <img src="https://img.shields.io/badge/English-0A66C2" alt="English" />
  <a href="./README_zh.md"><img src="https://img.shields.io/badge/%E4%B8%AD%E6%96%87-555555" alt="Chinese" /></a>
</p>

<p align="center">
  <strong>Multi-stage AI short-video agent workflow</strong><br />
  Topic or keywords in — script, footage, voice, subtitles, and final video out.
</p>

> Turn a video topic into a publish-ready short clip through an explainable agent pipeline —
> configure LLM, footage, voice, and subtitles in WebUI, then generate via WebUI, API, CLI, or Agent Skill.

<p align="center">
  <a href="https://github.com/ByteTitan-star/VideoGen-Agent"><strong>View repository</strong></a>
  &nbsp;·&nbsp;
  <a href="https://github.com/ByteTitan-star/VideoGen-Agent/blob/main/docs/webui.jpg"><strong>WebUI preview</strong></a>
  &nbsp;·&nbsp;
  <a href="NOTICE.md"><strong>Attribution</strong></a>
</p>

## What is VideoGen-Agent?

VideoGen-Agent is an agent-oriented workspace for short-video creation. Creators start with a topic or script, move through script writing, footage matching, voice synthesis, subtitle rendering, and final composition, then receive an HD clip — with optional cross-platform publishing — through WebUI, REST API, CLI, or a local Agent Skill helper.

The project is a branded derivative of [MoneyPrinterTurbo](https://github.com/harry0703/MoneyPrinterTurbo) (MIT). The core engine is shared; the product story is **multi-agent orchestration** with a clearer, reusable pipeline.

## Agent pipeline

| Stage | Agent | Key output |
| --- | --- | --- |
| Script | Script Agent | Topic → script and search keywords |
| Material | Material Agent | Local / stock / AI-generated footage |
| Voice | Voice Agent | TTS narration or uploaded audio |
| Subtitle | Subtitle Agent | Timed subtitles and styling |
| Compose | Compose Agent | Final MP4 with BGM and effects |
| Publish | Publish Agent | Optional upload to short-video platforms |

## Product interface

| WebUI workspace | API docs |
| --- | --- |
| ![WebUI](docs/webui.jpg) | ![API Swagger](docs/api.jpg) |
| Configure agents, monitor progress, and generate from the browser. | REST endpoints for scripts, tasks, media, and downloads. |

**After launch you should see:** VG brand bar · six-stage Agent pipeline · four settings panels (script / video / audio / subtitle) · live stage progress during generation · a prominent **Generate Video** action.

## Core features

| Feature | Description |
| --- | --- |
| Multi-entry workflow | WebUI, API, CLI, and `docs/skill/vga_agent.py` Agent Skill |
| Explainable agents | Stage chips and progress banners show what the system is doing |
| Flexible LLM stack | OpenAI, Claude, Gemini, DeepSeek, Qwen, Ollama, LiteLLM gateways, and more |
| Rich media sources | Pexels, Pixabay, Coverr, local uploads, and AI video providers |
| Voice & subtitles | Edge / Azure / SiliconFlow / ElevenLabs / Fish Audio and edge or Whisper subtitles |
| Batch generation | Generate multiple candidates and pick the best result |
| Settings portability | Import/export presets and API-key backups (legacy MoneyPrinterTurbo compatible) |
| Optional publishing | Upload-Post integration for TikTok, Instagram, and YouTube Shorts |

## Requirements

| Item | Minimum | Recommended |
| --- | --- | --- |
| OS | Windows 10, macOS 11+, Linux | Latest stable |
| Python | 3.11+ | 3.11 |
| CPU | 4 cores | 8 cores+ |
| RAM | 4 GB | 16 GB+ |
| GPU | Optional | Helpful for Whisper / heavy local jobs |

## Quick start

### 1. Install

```shell
uv python install 3.11
uv sync --frozen
```

Without `uv`:

```shell
python3.11 -m venv .venv
source .venv/bin/activate   # Windows: .\.venv\Scripts\activate
pip install -r requirements.txt
```

Copy `config.example.toml` to `config.toml` on first run, or configure keys in WebUI **Settings**.

### 2. WebUI

```powershell
# Windows
.\webui.bat

# macOS / Linux
sh webui.sh
```

Open http://127.0.0.1:8501 and configure LLM + footage API keys before the first generation.

LAN access (Windows):

```powershell
set VGA_WEBUI_HOST=0.0.0.0
.\webui.bat
```

### 3. API

```shell
uv run python main.py
```

- Home: http://127.0.0.1:8080/
- OpenAPI: http://127.0.0.1:8080/docs
- ReDoc: http://127.0.0.1:8080/redoc

### 4. CLI

```shell
uv run python cli.py --video-subject "How AI changes daily life"
uv run python cli.py --help
```

### 5. Docker

```shell
cp config.example.toml config.toml
docker compose up
```

- WebUI: http://127.0.0.1:8501
- API: http://127.0.0.1:8080/docs

## Agent Skill

For Cursor / Claude Code style agents that can run local helpers:

- `docs/skill/SKILL.md`
- `docs/skill/vga_agent.py` (legacy alias: `mpt_agent.py`)

Point the skill prompt at this repository path to install, configure, and trigger generation locally.

## Resources

| Resource | Path |
| --- | --- |
| Background music | `resource/songs` |
| Fonts | `resource/fonts` |
| Whisper model (optional) | `./models/whisper-large-v3` |

## FAQ

<details>
<summary>How do I publish to TikTok / Instagram / YouTube Shorts?</summary>

Create an API key at [Upload-Post](https://upload-post.com/) and add it to `config.toml`:

```toml
[app]
upload_post_enabled = true
upload_post_api_key = "your-api-key"
upload_post_username = "your-username"
upload_post_platforms = ["tiktok", "instagram", "youtube"]
upload_post_auto_upload = true
upload_post_youtube_privacy_status = "public"
```

</details>

<details>
<summary>WebUI port already in use?</summary>

`webui.bat` / `webui.sh` will try nearby ports automatically. You can also set `VGA_WEBUI_PORT` (legacy: `MPT_WEBUI_PORT`) or run the CLI instead.

</details>

## Attribution

- Upstream: [MoneyPrinterTurbo](https://github.com/harry0703/MoneyPrinterTurbo) by harry0703
- Details: [NOTICE.md](NOTICE.md)

## License

MIT © ByteTitan-star, 2026 — see [LICENSE](LICENSE).
