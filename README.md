# PyWebWatch: 网页内容实时监控脚本

**PyWebWatch** 是一个轻量级、可配置的网页内容变更监控工具。它使用 **Playwright** 模拟浏览器行为，能够准确捕获动态加载的内容，并通过 **Webhook** 实时通知你关注的网页内容变化。

## 📦 项目结构

```
pywebwatch/
├── config.yaml          # 配置文件（自定义监控目标和参数）
├── main.py              # 主程序入口
├── core/
│   ├── browser.py       # 浏览器管理 (Playwright)
│   ├── detector.py      # 变更检测 (内容对比)
│   ├── notifier.py      # Webhook推送 (Requests)
│   └── storage.py       # 数据存储 (SQLite)
├── requirements.txt     # 依赖列表
└── README.md            # 使用说明
```

## 🚀 快速使用

### 前提条件

确保你的系统安装了 Python 3.8+。

### 第一步：安装依赖

进入项目目录并安装所需的 Python 库和 Playwright 浏览器驱动。

```bash
# 进入项目目录
cd pywebwatch

# 安装 Python 依赖
pip install -r requirements.txt

# 安装 Playwright 浏览器驱动 (Chromium)
playwright install
```

### 第二步：配置监控目标

编辑 `config.yaml` 文件，定义你的监控目标和全局参数。

```yaml
global:
  check_interval: 300      # 检查间隔（秒），建议不低于300秒（5分钟）
  random_jitter: 60        # 随机延迟（秒），避免被识别为爬虫

targets:
  - name: "分析师博客最新文章"
    url: "https://example.com/posts"
    selector: ".post-content"
    webhook_url: "你的Discord/钉钉/Telegram Webhook地址"
```

**如何获取 CSS 选择器 (`selector`)?**

1. 在浏览器中打开目标网页。
2. 右键点击你想要监控的内容，选择 **“检查”** (Inspect)。
3. 在开发者工具中，右键点击对应的 HTML 元素。
4. 选择 **Copy** -> **Copy selector**。
5. 将复制的选择器粘贴到 `config.yaml` 的 `selector` 字段。

### 第三步：运行

```bash
python main.py
```

程序将开始循环检查，并在检测到内容变更时发送 Webhook 通知。

## 🎯 Webhook支持

本脚本通过发送标准的 JSON Payload 来兼容大多数 Webhook 服务，包括但不限于：

*   **Discord**
*   **钉钉 (DingTalk)**
*   **飞书 (Feishu)**
*   **Telegram (通过 Bot API)**
*   **Slack**

请确保你填写的 `webhook_url` 是有效的，并且能够接收 POST 请求。

## 💡 部署建议

由于本脚本使用了 **Playwright**，它需要一个完整的浏览器环境来运行。

### 推荐部署环境

*   **Vercel/Netlify**：**不推荐**，它们主要用于静态或无头函数，难以支持 Playwright 这种需要完整浏览器环境的应用。
*   **云服务器 (VPS)**：如 AWS EC2, Google Cloud, 阿里云等，这是最稳定和推荐的方式。
*   **Docker 容器**：使用包含 Playwright 依赖的 Docker 镜像进行部署，可以确保环境一致性。
*   **Heroku/Render**：使用支持 Docker 或 Buildpack 的服务，并确保安装了 Playwright 所需的系统依赖。

**注意：** 部署时，请确保你的运行环境有足够的内存和 CPU 资源来运行无头浏览器。
