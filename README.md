# DisBot

基于 **Python 3.15** 和 **discord.py** 的 Discord 机器人项目。

## 项目结构

```
.
├── main.py           # 机器人主程序
├── requirements.txt  # Python 依赖
├── Dockerfile        # Docker 镜像构建文件
├── docker-compose.yaml # Docker Compose 编排
├── .env.example      # 环境变量模板
├── .gitignore        # Git 忽略规则
├── LICENSE           # MIT 许可证
└── README.md         # 项目说明
```

## 快速开始

### 1. 克隆仓库

```bash
git clone https://github.com/stavejobs/myov.git
cd myov
git checkout disbot
```

### 2. 配置环境变量

复制环境变量模板并填入你的 Discord 机器人令牌：

```bash
cp .env.example .env
```

编辑 `.env` 文件，填写 `DISCORD_TOKEN`（在 [Discord 开发者平台](https://discord.com/developers/applications) 获取）。

### 3. 本地运行

```bash
# 创建虚拟环境
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate

# 安装依赖
pip install -r requirements.txt

# 运行机器人
python main.py
```

### 4. 使用 Docker 运行

```bash
# 构建并启动
docker-compose up -d --build

# 查看日志
docker-compose logs -f

# 停止
docker-compose down
```

### 5. 使用 Docker Compose 构建（Python 3.15）

```bash
docker compose up -d --build
```

## 可用命令

| 命令 | 说明 | 权限 |
|------|------|------|
| `!ping` | 检查机器人延迟 | 所有人 |
| `!hello` | 向机器人打招呼 | 所有人 |
| `!info` | 显示机器人信息 | 所有人 |
| `!clear [数量]` | 清除消息（默认 5 条） | 管理消息权限 |
| `!github <语言> [数量]` | 查询 GitHub 本周开源仓库热榜 | 所有人 |

## 环境变量

| 变量 | 说明 | 默认值 |
|------|------|--------|
| `DISCORD_TOKEN` | Discord 机器人令牌（必填） | — |
| `COMMAND_PREFIX` | 命令前缀 | `!` |
| `BOT_NAME` | 机器人显示名称 | `DisBot` |

## `!github` 命令说明

查询 GitHub Trending 本周开源仓库热榜。

### 用法

```
!github <语言> [数量]
```

### 参数

| 参数 | 说明 | 示例 |
|------|------|------|
| `<语言>` | 编程语言，必填 | `python`、`typescript`、`javascript` |
| `[数量]` | 显示条数（可选），范围 1~20，默认 10 | `5`、`10`、`20` |

### 示例

```text
!github python        # 本周 Python 热榜前 10 名
!github typescript 5  # 本周 TypeScript 热榜前 5 名
!github javascript 20 # 本周 JavaScript 热榜前 20 名
```

### 支持的语言

- `python`
- `typescript`
- `javascript`

### 数据来源

数据来自 [GitHub Trending](https://github.com/trending)，时间范围为 `since=weekly`（本周）。

## 许可证

[MIT License](LICENSE)