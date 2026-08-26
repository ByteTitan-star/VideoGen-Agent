<div align="center">

# VideoGen-Agent

### 多阶段 AI 短视频生成 Agent 工作流

输入视频**主题**或**关键词**，自动完成脚本撰写、素材匹配、配音、字幕与成片合成。

[![GitHub](https://img.shields.io/github/repo/ByteTitan-star/VideoGen-Agent?style=flat-square)](https://github.com/ByteTitan-star/VideoGen-Agent)

[简体中文](README.md) | [English](README-en.md) | [致谢与来源](NOTICE.md)

</div>

## 原创定位

本项目基于优秀开源项目 [MoneyPrinterTurbo](https://github.com/harry0703/MoneyPrinterTurbo) 改造，
核心引擎与其同源，但产品叙事改为 **Agent 编排**：

| Agent 角色 | 职责 |
| --- | --- |
| Script Agent | 根据主题生成文案与素材检索关键词 |
| Material Agent | 匹配本地/在线/AI 生成素材 |
| Voice Agent | TTS 配音与音色选择 |
| Subtitle Agent | 字幕时间轴与样式渲染 |
| Compose Agent | 画面、音频、BGM 合成高清短视频 |
| Publish Agent | 可选一键发布到短视频平台 |

面向学习与作品集：强调可解释的流水线、可配置的 LLM/TTS/素材源，以及 WebUI / API / CLI / Skill 多入口。

> 法律与开源合规：见 [NOTICE.md](NOTICE.md) 与 [LICENSE](LICENSE)。请勿删除原作者版权信息。

## 界面预览

当前 WebUI 已品牌化为 VideoGen-Agent：

| 区域 | 你看到的内容 |
| --- | --- |
| 顶部栏 | VG Logo、项目名、版本号、任务管理 / 设置 |
| Agent 链路 | 脚本 → 素材 → 配音 → 字幕 → 合成 → 发布 |
| 四列面板 | Script / Material / Voice / Subtitle Agent 分区标题 |
| 结果区 | Compose Agent 状态条（生成中 / 成功 / 失败） |
| 侧栏 | 关于本项目、快速上手、GitHub 入口 |

上游截图仅作功能参考（布局已改）：

<h4 align="center">WebUI（上游参考）</h4>

![](docs/webui-preview.svg)

<h4 align="center">API</h4>

![](docs/api.jpg)

## 功能特性

- [x] **AI Agent / WebUI / API / CLI** 四种使用方式，代码按控制器、服务、模型分层
- [x] **AI 自动生成视频脚本**，也支持自定义脚本
- [x] 多种高清尺寸：竖屏 `1080x1920`、横屏 `1920x1080`
- [x] **批量视频生成**，一次产出多个成片再择优
- [x] 多语言脚本、Edge / Azure / 多云 TTS、字幕样式与背景音乐
- [x] 本地素材 + Pexels / Pixabay / Coverr，以及 AI 文生视频素材
- [x] 主流大模型与聚合网关（OpenAI、Claude、Gemini、DeepSeek、通义、Ollama 等）
- [x] 可选发布到 TikTok / Instagram / YouTube Shorts
- [x] 设置预设导入导出与 API Key 备份恢复

## 作品参考

以下示例视频来自上游 MoneyPrinterTurbo 公开素材库，用于演示同类流水线效果：

- 竖屏/横屏样例页：[mpt-assets](https://harry0703.github.io/mpt-assets/)

## 启动后你会看到

1. 顶部 **VG** 品牌栏 + 版本号  
2. **Agent 生成链路**：脚本 → 素材 → 配音 → 字幕 → 合成 → 发布  
3. 生成时 **Agent 执行进度** 会按任务进度高亮当前阶段  
4. 四列设置卡片：文案 / 视频 / 音频 / 字幕  
5. 底部醒目的「生成视频」主按钮  

首次使用请在「设置」中配置 LLM 与素材源 API Key。

## 配置要求

- 系统：Windows 10、macOS 11+、主流 Linux
- Python **3.11+**（推荐 3.11）
- GPU 非必须；本地 Whisper / 批量处理时建议独立显卡

| 项目 | 最低 | 推荐 | 理想 |
| ---- | ---- | ---- | ---- |
| CPU  | 4 核 | 6–8 核 | 8 核+ |
| RAM  | 4 GB | 8 GB | 16 GB+ |
| GPU  | 非必须 | 4 GB+ | 8 GB+ |

## 快速开始

### ① 配置

首次启动会根据 `config.example.toml` 自动创建 `config.toml`。
也可在 WebUI「基础设置」中配置 LLM、素材源与 API Key。

### ② 用 uv 安装依赖（推荐）

```shell
uv python install 3.11
uv sync --frozen
```

不用 uv 时：

```shell
python3.11 -m venv .venv
# Windows: .\.venv\Scripts\activate
source .venv/bin/activate
pip install -r requirements.txt
```

### ③ 启动 WebUI

**Windows**

```powershell
.\webui.bat
```

局域网访问可先执行：`set VGA_WEBUI_HOST=0.0.0.0`（仍兼容 `MPT_WEBUI_HOST`）

**macOS / Linux**

```shell
sh webui.sh
# 或：VGA_WEBUI_HOST=0.0.0.0 sh webui.sh
```

浏览器打开 http://127.0.0.1:8501 （空白页时换 Chrome / Edge）

启动后你会看到：

1. 顶部 **VG** 品牌栏与版本号  
2. **Agent 生成链路**：脚本 → 素材 → 配音 → 字幕 → 合成 → 发布  
3. 生成时 **Agent 执行进度** 会按任务进度高亮当前阶段  
4. 四列设置卡片：文案 / 视频 / 音频 / 字幕  
5. 底部醒目的「生成视频」主按钮  

首次使用请在「设置」中配置 LLM 与素材源 API Key。

### ④ 启动 API

```shell
uv run python main.py
```

文档：

- 首页（Agent 链路说明）：http://127.0.0.1:8080/
- OpenAPI：http://127.0.0.1:8080/docs
- ReDoc：http://127.0.0.1:8080/redoc

### ⑤ 纯 CLI 生成

```shell
uv run python cli.py --video-subject "人工智能如何改变日常生活"
uv run python cli.py --help
```

### Docker

```shell
# 先复制配置
copy config.example.toml config.toml   # Windows
# cp config.example.toml config.toml   # macOS/Linux

docker compose up
```

- WebUI：http://127.0.0.1:8501  
- API 首页：http://127.0.0.1:8080/  
- API 文档：http://127.0.0.1:8080/docs  

## Agent Skill

若你的 AI Agent 支持读取本地 Skill，可参考仓库内：

- `docs/skill/SKILL.md`
- `docs/skill/vga_agent.py`（兼容别名：`mpt_agent.py`）

把提示词改为指向本仓库路径即可在本机完成安装、配置与生成。

## 语音 / 字幕 / 资源

- **TTS**：默认 Edge TTS（WebUI 中称 Azure TTS V1），另支持 Azure V2、SiliconFlow、Gemini、MiMo、ElevenLabs、Chatterbox、Fish Audio 等
- **字幕**：`edge`（默认，快）或 `whisper`（更准，可需 GPU）；模型可放在 `./models/whisper-large-v3`
- **BGM**：`resource/songs`
- **字体**：`resource/fonts`

## 常见问题（节选）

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

`webui.sh` / `webui.bat` 会尽量自动换端口；也可检查防火墙，或改用 CLI：`uv run python cli.py --video-subject "..."`。

</details>

## 致谢

- 上游项目：[MoneyPrinterTurbo](https://github.com/harry0703/MoneyPrinterTurbo) by harry0703
- 详细说明见 [NOTICE.md](NOTICE.md)

## License

MIT — 见 [LICENSE](LICENSE)
