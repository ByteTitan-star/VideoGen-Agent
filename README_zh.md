<h1 align="center">🎬 VideoGen-Agent</h1>

<p align="center">
  <a href="https://github.com/ByteTitan-star/VideoGen-Agent/releases/tag/v1.0.0"><img src="https://img.shields.io/badge/VideoGen-v1.0.0-0ea5e9" alt="VideoGen-Agent v1.0.0" /></a>
  <img src="https://img.shields.io/badge/python-3.11+-3776AB" alt="Python 3.11+" />
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-yellow.svg" alt="License: MIT" /></a>
  <a href="./README.md"><img src="https://img.shields.io/badge/English-0A66C2" alt="English" /></a>
  <img src="https://img.shields.io/badge/%E4%B8%AD%E6%96%87-555555" alt="Chinese" />
</p>

<p align="center">
  <strong>多阶段 AI 短视频生成 Agent 工作流</strong><br />
  输入视频主题或关键词，自动完成脚本、素材、配音、字幕与成片合成。
</p>

> 用可解释的 Agent 流水线，把视频主题变成可发布的短视频成片——
> 在 WebUI 中配置 LLM、素材源、配音与字幕，再通过 WebUI、API、CLI 或 Agent Skill 触发生成。

<p align="center">
  <a href="https://github.com/ByteTitan-star/VideoGen-Agent"><strong>查看仓库</strong></a>
  &nbsp;·&nbsp;
  <a href="https://github.com/ByteTitan-star/VideoGen-Agent/blob/main/docs/webui.jpg"><strong>WebUI 预览</strong></a>
  &nbsp;·&nbsp;
  <a href="NOTICE.md"><strong>致谢与来源</strong></a>
</p>

## VideoGen-Agent 是什么

VideoGen-Agent 是一个面向短视频创作的 Agent 工作区。创作者从主题或脚本出发，依次完成文案撰写、素材匹配、配音合成、字幕渲染与成片合成，并可选择一键发布到短视频平台。支持 WebUI、REST API、CLI 以及本地 Agent Skill 四种入口。

本项目基于 [MoneyPrinterTurbo](https://github.com/harry0703/MoneyPrinterTurbo)（MIT）二次创作，核心引擎同源，产品叙事强调**多 Agent 编排**与可复用的生成流水线。

## Agent 生成链路

| 阶段 | Agent | 阶段产出 |
| --- | --- | --- |
| 脚本 | Script Agent | 主题 → 文案与素材检索关键词 |
| 素材 | Material Agent | 本地 / 在线库存 / AI 生成素材 |
| 配音 | Voice Agent | TTS 配音或上传音频 |
| 字幕 | Subtitle Agent | 字幕时间轴与样式 |
| 合成 | Compose Agent | 画面、音频、BGM 合成高清短视频 |
| 发布 | Publish Agent | 可选发布到短视频平台 |

## 产品界面

| WebUI 工作区 | API 文档 |
| --- | --- |
| ![WebUI](docs/webui.jpg) | ![API Swagger](docs/api.jpg) |
| 在浏览器中配置 Agent、查看进度并生成视频。 | 提供脚本、任务、素材与下载等 REST 接口。 |

**启动后你会看到：** VG 品牌栏 · 六阶段 Agent 链路 · 文案 / 视频 / 音频 / 字幕四列面板 · 生成时实时高亮当前阶段 · 醒目的「生成视频」主按钮。

首次使用请在「设置」中配置 LLM 与素材源 API Key。

## 核心特性

| 核心特性 | 说明 |
| --- | --- |
| 多入口工作流 | WebUI、API、CLI 与 `docs/skill/vga_agent.py` Agent Skill |
| 可解释 Agent | 阶段芯片与进度条展示当前执行到哪一步 |
| 灵活大模型 | OpenAI、Claude、Gemini、DeepSeek、通义、Ollama、LiteLLM 等 |
| 丰富素材源 | Pexels、Pixabay、Coverr、本地上传及 AI 文生视频 |
| 配音与字幕 | Edge / Azure / SiliconFlow / ElevenLabs / Fish Audio；edge 或 Whisper 字幕 |
| 批量生成 | 一次生成多个成片，择优使用 |
| 配置可迁移 | 设置预设与 API Key 备份导入导出（兼容旧版 MoneyPrinterTurbo） |
| 可选发布 | 通过 Upload-Post 发布到 TikTok、Instagram、YouTube Shorts |

## 环境要求

| 项目 | 最低 | 推荐 |
| --- | --- | --- |
| 系统 | Windows 10、macOS 11+、Linux | 最新稳定版 |
| Python | 3.11+ | 3.11 |
| CPU | 4 核 | 8 核+ |
| 内存 | 4 GB | 16 GB+ |
| GPU | 非必须 | Whisper / 本地重任务时建议 |

## 快速开始

### 1. 安装依赖

```shell
uv python install 3.11
uv sync --frozen
```

不使用 `uv` 时：

```shell
python3.11 -m venv .venv
# Windows: .\.venv\Scripts\activate
source .venv/bin/activate
pip install -r requirements.txt
```

首次启动会根据 `config.example.toml` 生成 `config.toml`，也可在 WebUI「设置」中填写密钥。

### 2. 启动 WebUI

```powershell
# Windows
.\webui.bat

# macOS / Linux
sh webui.sh
```

浏览器打开 http://127.0.0.1:8501（空白页可换 Chrome / Edge）。

局域网访问（Windows）：

```powershell
set VGA_WEBUI_HOST=0.0.0.0
.\webui.bat
```

仍兼容旧环境变量 `MPT_WEBUI_HOST`。

### 3. 启动 API

```shell
uv run python main.py
```

- 首页：http://127.0.0.1:8080/
- OpenAPI：http://127.0.0.1:8080/docs
- ReDoc：http://127.0.0.1:8080/redoc

### 4. CLI 生成

```shell
uv run python cli.py --video-subject "人工智能如何改变日常生活"
uv run python cli.py --help
```

### 5. Docker

```shell
copy config.example.toml config.toml   # Windows
# cp config.example.toml config.toml   # macOS/Linux

docker compose up
```

- WebUI：http://127.0.0.1:8501
- API 文档：http://127.0.0.1:8080/docs

## Agent Skill

若你的 AI Agent 支持读取本地 Skill，可参考：

- `docs/skill/SKILL.md`
- `docs/skill/vga_agent.py`（兼容别名：`mpt_agent.py`）

将提示词指向本仓库路径，即可在本机完成安装、配置与生成。

## 资源目录

| 资源 | 路径 |
| --- | --- |
| 背景音乐 | `resource/songs` |
| 字体 | `resource/fonts` |
| Whisper 模型（可选） | `./models/whisper-large-v3` |

## 常见问题

<details>
<summary>如何发布到 TikTok / Instagram / YouTube Shorts？</summary>

在 [Upload-Post](https://upload-post.com/) 获取 API Key，写入 `config.toml`：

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
<summary>WebUI 打不开或端口被占用？</summary>

`webui.bat` / `webui.sh` 会自动尝试附近端口；也可设置 `VGA_WEBUI_PORT`（兼容 `MPT_WEBUI_PORT`），或改用 CLI 生成。

</details>

## 致谢

- 上游项目：[MoneyPrinterTurbo](https://github.com/harry0703/MoneyPrinterTurbo) by harry0703
- 详细说明：[NOTICE.md](NOTICE.md)

## 许可证

MIT © ByteTitan-star, 2026 — 详见 [LICENSE](LICENSE)。
