# Python Study

**从语法练习到工程实践 —— 一份持续演进的 Python 学习档案**

![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB?logo=python&logoColor=white)
![Scripts](https://img.shields.io/badge/scripts-452-0F9D58)
![Lines](https://img.shields.io/badge/lines-46K-2B6CB0)
![Commits](https://img.shields.io/badge/commits-330-6B46C1)
![License](https://img.shields.io/badge/license-MIT-black)
![Sync](https://img.shields.io/badge/mirror-GitHub%20/%20Gitee-00A98F)

> 始于 2019-10-10。不是一份教程，而是一条可回溯的学习轨迹：从 `turtle` 画图和闰年判断，走到 Scrapy 分布式采集、Pandas / Spark 数据分析、多平台自动化、媒体资产处理与科研数据流水线。

---

## 目录

- [项目全景](#项目全景)
- [学习演进路径](#学习演进路径)
- [精选工程](#精选工程)
- [目录索引](#目录索引)
- [环境与快速开始](#环境与快速开始)
- [工程化与自动化](#工程化与自动化)
- [学习笔记](#学习笔记)
- [许可](#许可)

---

## 项目全景

| 维度 | 现状 |
| --- | --- |
| 代码规模 | 452 个 Python 脚本，约 46,000 行，29 个顶层目录 |
| 时间跨度 | 2019 年至今，330 次提交 |
| 技术覆盖 | 基础语法 / 标准库 / 网络爬虫 / 数据分析 / Spark / Web / GUI / 自动化 / 媒体处理 |
| 应用落点 | 公开数据采集与结构化、定时指标采样、论文阅读辅助、音频资产整理、多平台内容分发 |
| 持续集成 | GitHub Actions 自动镜像至 Gitee，Dependabot 依赖巡检与自动合并 |

设计取向：**以问题驱动学习**。每个阶段都由具体任务牵引——采集公开数据并结构化入库、把数百个音频按容量切分到子目录、给多平台写自动评论机器人、为论文备考做提词器——在真实数据、真实异常、真实边界条件里打磨代码。

---

## 学习演进路径

```mermaid
flowchart LR
    A["01 基础语法<br/>Base / 进阶<br/>变量 · 结构 · 函数 · OOP"] --> B["02 网络与采集<br/>Spider / Scrapy<br/>urllib · requests · XPath · bs4 · Selenium"]
    B --> C["03 数据分析<br/>src/DataAnalysis<br/>NumPy · Pandas · Seaborn · Spark"]
    C --> D["04 服务与交互<br/>Flask_* / WebCode / GUI<br/>HTTP · TCP/UDP · Tkinter"]
    D --> E["05 工程化实战<br/>Audio / Auto / Paper / Utility<br/>断点续跑 · 回滚 · 文件锁 · SQLite"]
    E --> F["06 领域数据流水线<br/>公开采集 · 定时采样<br/>采集 → 清洗 → 入库 → 统计"]
```

### 阶段一：语言基础与标准库

`Base/` 按 01–17 编号组织，覆盖 `turtle` 绘图、变量与字符串、运算符、选择/循环结构、列表/集合/字典、函数、面向对象、异常处理；`进阶/` 以 `code*` 系列延伸到文件与 CSV 操作、正则、时间、模块、魔法方法、多线程 socket、Tkinter 与面向对象综合项目（学生管理系统、名片管理系统、抽奖器、计算器）。

### 阶段二：网页采集与 Scrapy 框架

`Spider/` 完整保留了从 `urllib` 到 `requests`、从 XPath / JsonPath / BeautifulSoup 到 Selenium 无头浏览器、从单请求到代理与 Cookie 登录的技术递进；`Spider/Notes.md` 是配套的框架笔记（引擎、调度器、下载器、Item Pipeline、CrawlSpider、日志等级）。`Spider/scrapy_*` 与 `Scrapy_spider_practice/` 收录 58 同城、百度、汽车之家、当当、豆瓣、读书网、BOSS 直聘、51Job 等十余个真实站点爬虫。

### 阶段三：数据分析与分布式计算

`src/DataAnalysis/` 是全仓代码量最大的模块（15,500+ 行），按三段式推进：

| 子模块 | 主题 |
| --- | --- |
| `BeginnertoAdvanced/` | Python 数据分析基础与数据结构 |
| `Data_Wrangling/` | IPython、NumPy、Pandas 数据加载/清洗/重塑/聚合、时间序列、可视化与建模库 |
| `Proficient/` | Pandas 统计分析、Seaborn、数据存储、Spark RDD / SQL / Streaming、销售与房价案例分析，以及携程 / 大众点评 / 链家三个分层爬虫实战（`main` / `spider` / `parser` / `storage`） |

### 阶段四：Web 服务、网络编程与桌面应用

`Flask_Douban/`、`Flask_Boss/`、`Flask_Test/` 实践路由与模板渲染；`WebCode/` 涵盖 TCP 服务端/客户端、UDP 编程与 HTTP 服务；`GUI/`、`Game/snake.py` 则是 Tkinter 图形界面与游戏练习。

---

## 精选工程

以下不是练习脚本，而是具备完整输入、状态管理与异常处理的工具型项目。

### 1. 公开数据采集与结构化流水线

面向公开数据源的采集 → 清洗 → 入库闭环，对应实际科研数据需求：

| 环节 | 能力 |
| --- | --- |
| 列表采集 | 请求重试、随机 UA、断点进度文件、线程池并发、Selenium 应对动态渲染 |
| 详情补全 | 按记录 ID 构造详情 URL，无头浏览器抓取明细字段 |
| 清洗校验 | 字段规范化、去重统计、Excel 样式输出 |
| 入库与汇总 | 分批导入 SQLite、导入进度与日志、按名称聚合统计 |

### 2. 音频资产工具链 `Audio/`

- **MP3 Folder Splitter v2.0**（`Audio/MP3FolderSplitter/`）：模块化分层（`scanner` / `grouper` / `companion` / `organizer` / `recovery`），按十进制 MB 软上限智能装箱、伴生文件识别、JSON 操作日志、中断恢复与 `--undo` 回滚，支持 `--dry-run` 预览与 `--gui`。
  ```bash
  python3 main.py ~/Music/A --dry-run
  python3 main.py --resume
  python3 main.py --undo <session>
  ```
- **YouTube 音频下载 Pro**（`download_youtube_audio_pro.py`，1155 行）：基于 `yt_dlp`，支持播放列表识别、 lyrics / 封面匹配、按子目录归档、TLS 与 403 容错。
- **格式转换与批处理**：`convert_to_mp3.py`（FFmpeg 批量转 MP3）、`process_audio.sh`（M4A 批量优化），以及 `Utility/MusicTagger/music_tagger.py`（批量写入歌词与封面）。

### 3. 多平台自动化 `Auto/`

`RainBot` 系列覆盖小红书、知乎、B 站、掘金、简书、微博六个平台。`BaseBot.py` 统一封装 Chrome 版本探测与驱动匹配、随机等待与显式等待；`comment_db.py` 用 SQLite + `Platform` 枚举做跨平台的评论去重与状态记录；`RainBot.py` 以多线程并发调度。

### 4. 论文与阅读辅助 `Paper/`

- `pdf_night_mode.py`：PyMuPDF 渲染 + 自适应 DPI 计算，生成低体积夜间反色 PDF。
- `web_teleprompter.py`：Flask 驱动的网页提词器，支持按句分段、滚动速度与焦点行高亮；另有 `paper_teleprompter.py` 的 Tkinter 版本。

### 5. 效率与运维工具 `Utility/` / `other/`

| 工具 | 路径 | 说明 |
| --- | --- | --- |
| 异步加载采集 | `Utility/spider_163.py` | 分析网易邮箱注册等 AJAX 接口，随机 UA 与请求伪装 |
| 视频批量下载 | `Utility/youtube_downloader.py` | URL 列表模式、Chrome Cookie 读取、清晰度选择、音视频合并、断点归档 |
| 课程资源下载 | `Utility/ivydad_mac_tools/` | 按 JSON 清单批量下载课程视频并转音频 |
| 缓存清理 GUI | `other/scan_and_clean_cache.py` | PySide6 多线程 Mac 缓存清理助手 |
| 文档转语音 | `other/tts.py` | Pandoc + edge-tts，DOCX → Markdown → 语音 |
| 环境脚本 | `other/setup_env.sh`、`other/deep_clean.sh` | 虚拟环境重建与磁盘清理 |

### 6. 定时指标采样与持久化 `Traffic/traffic_monitor.py`

`schedule` 定时采集公开指标并写入本地 SQLite，是「定时调度 + 持久化」的小型数据采样闭环。

---

## 目录索引

```
Python_Study/
├── Base/                      # 基础语法 01–17（turtle → 异常处理）
├── 进阶/                       # 标准库与综合练习（文件、正则、OOP、Tkinter、socket）
├── Spider/                    # 爬虫体系：urllib → requests → Selenium → Scrapy
│   ├── Notes.md               # 爬虫与 Scrapy 系统笔记
│   ├── *_spider*.py           # 公开数据采集与结构化流水线
│   └── scrapy_*/              # 各站点 Scrapy 工程
├── Scrapy_spider_practice/    # Scrapy 综合实战（51Job / 豆瓣 / BOSS / 汽车之家）
├── src/DataAnalysis/          # 数据分析体系：NumPy / Pandas / Seaborn / Spark
├── Auto/                      # 多平台自动化机器人
├── Audio/                     # 音频下载、格式转换、文件夹装箱工具链
├── Paper/                     # PDF 夜间模式与论文提词器
├── Utility/                   # 采集、下载、图片、标签等通用工具
├── Flask_*/  WebCode/  GUI/   # Web 服务、TCP/UDP 网络编程、桌面界面
├── Traffic/                   # 定时指标采样与持久化
├── other/                     # 工具脚本与 requirements.txt
├── DataAnalusispackage/  utils/  # 自封装日志、时间、调试模块
└── .github/workflows/         # CI：Gitee 镜像同步、Dependabot 自动合并
```

---

## 环境与快速开始

本项目以 **macOS + Python 3** 为主，推荐使用独立的 `py_arm64` 虚拟环境：

```bash
# 方式一：按项目脚本重建环境
bash other/setup_env.sh
source activate py_arm64

# 方式二：使用固定解释器安装依赖
/Users/adam/envs/py_arm64/bin/python -m pip install -r other/requirements.txt
```

常用第三方依赖集中在 `other/requirements.txt`（`requests`、`beautifulsoup4`、`lxml`、`scrapy`、`selenium`、`pandas`、`numpy`、`pymysql`、`PyMuPDF`、`yt-dlp`、`PySide6`、`edge-tts`、`flask` 等）。

运行示例：

```bash
# 基础语法
python3 Base/01_turtle/*.py

# 数据分析
python3 src/DataAnalysis/Data_Wrangling/14.data_analysis_example.py

# 网页提词器
python3 Paper/web_teleprompter.py

# 音频文件夹装箱（先预览）
python3 Audio/MP3FolderSplitter/main.py ~/Music/A --dry-run
```

> 部分脚本内含有指向本机目录的绝对路径（如音频输出目录、iCloud 论文目录），运行前按需修改顶部配置区。

---

## 工程化与自动化

| 能力 | 配置 | 说明 |
| --- | --- | --- |
| 双仓库镜像 | `.github/workflows/sync-gitee.yml` | `master` / `main` 推送时自动镜像同步至 Gitee |
| 依赖巡检 | `.github/dependabot.yml` | 每周扫描 `/other` 的 pip 依赖 |
| 自动合并 | `.github/workflows/dependabot-auto-merge.yml` | Dependabot PR 通过检查后自动合并 |
| 优雅退出 | `Utility/graceful_exit.py` | `SIGINT` / `SIGTERM` 信号 + `threading.Event` 协同停止长任务 |

---

## 学习笔记

- `Spider/Notes.md`：XPath、JsonPath、BeautifulSoup、Selenium、requests、Scrapy 架构与工作原理、CrawlSpider、数据入库、Scrapy Shell 等完整笔记。
- `进阶/Notes.txt`：标准库与进阶练习记录。
- `merged_table.md`、`DataAnalusispackage/`：数据整理与自封装工具模块。

---

## 许可

[MIT License](LICENSE) — Copyright (c) 2019 燕云少君
