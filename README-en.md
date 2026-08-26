<div align="center">

# VideoGen-Agent

### Multi-stage AI short-video agent workflow

Topic or keyword in — script, footage, voice, subtitles, and final video out.

[![GitHub](https://img.shields.io/github/repo/ByteTitan-star/VideoGen-Agent?style=flat-square)](https://github.com/ByteTitan-star/VideoGen-Agent)

[English](README-en.md) | [简体中文](README.md) | [Attribution](NOTICE.md)

</div>

## Positioning

VideoGen-Agent is a branded derivative of [MoneyPrinterTurbo](https://github.com/harry0703/MoneyPrinterTurbo) (MIT). The engine is the same; the product story is **agent orchestration**:

| Agent | Role |
| --- | --- |
| Script Agent | Topic → script + search keywords |
| Material Agent | Local / stock / AI-generated footage |
| Voice Agent | TTS voice selection and synthesis |
| Subtitle Agent | Timed subtitles and styling |
| Compose Agent | Video + audio + BGM merge |
| Publish Agent | Optional upload to short-video platforms |

## Screenshots

Current WebUI branding:

| Area | What you see |
| --- | --- |
| Top bar | VG logo, project name, version, task manager / settings |
| Agent pipeline | Script → Material → Voice → Subtitle → Compose → Publish |
| Four panels | Script / Material / Voice / Subtitle Agent headers |
| Result area | Compose Agent status banner |
| Sidebar | About, quick start, GitHub link |

Upstream screenshots are kept only as feature references:

![](docs/webui-preview.svg)

## Features

- WebUI, API, CLI, and Agent Skill entry points
- Batch generation, multi-language scripts, rich TTS providers
- Stock sources (Pexels, Pixabay, Coverr) and AI video materials
- Settings preset import/export with legacy MoneyPrinterTurbo compatibility

## Requirements

- Python **3.11+**
- Windows 10+, macOS 11+, or Linux
- GPU optional (helpful for Whisper and heavy local processing)

## Quick start

```shell
uv python install 3.11
uv sync --frozen

# Windows
.\webui.bat

# macOS / Linux
sh webui.sh

# API
uv run python main.py

# CLI
uv run python cli.py --video-subject "How AI changes daily life"
```

- WebUI: http://127.0.0.1:8501  
- API home: http://127.0.0.1:8080/  
- OpenAPI: http://127.0.0.1:8080/docs  
- ReDoc: http://127.0.0.1:8080/redoc  

LAN access (Windows):

```powershell
set VGA_WEBUI_HOST=0.0.0.0
.\webui.bat
```

## Docker

```shell
cp config.example.toml config.toml
docker compose up
```

## Agent Skill

- `docs/skill/SKILL.md`
- `docs/skill/vga_agent.py` (legacy alias: `mpt_agent.py`)

## After You Start

You should see:

1. The **VG** brand bar with version  
2. The **Agent pipeline**: Script → Material → Voice → Subtitle → Compose → Publish  
3. **Live Agent progress** highlighting the current stage while a task runs  
4. Four settings cards: script / video / audio / subtitle  
5. A prominent **Generate Video** primary button  

Configure LLM and footage API keys under Settings on first run.

## License

MIT — see [LICENSE](LICENSE). Upstream attribution in [NOTICE.md](NOTICE.md).
