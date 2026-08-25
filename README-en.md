<div align="center">

# VideoGen-Agent

### Agent-oriented AI short-video generation

Give a **topic** or **keyword** — get script, footage, voice, subtitles, and an HD short video.

[English](README-en.md) | [简体中文](README.md) | [Attribution](NOTICE.md)

</div>

## Positioning

VideoGen-Agent is a branded derivative of
[MoneyPrinterTurbo](https://github.com/harry0703/MoneyPrinterTurbo) (MIT).
The core pipeline is the same; the product framing is an **agent orchestration** story:

Script → Material → Voice → Subtitle → Compose → (optional) Publish.

See [NOTICE.md](NOTICE.md) for license attribution.

## Quick start

```shell
uv python install 3.11
uv sync --frozen
# Windows: .\webui.bat
# macOS/Linux: sh webui.sh
uv run python main.py          # API on :8080
uv run python cli.py --video-subject "How AI changes daily life"
```

Docker: copy `config.example.toml` → `config.toml`, then `docker compose up`.

## License

MIT — see [LICENSE](LICENSE). Upstream copyright retained.
