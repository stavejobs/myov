# 基础镜像：Python 3.15
FROM python:3.15-slim

# 工作目录
WORKDIR /app

# 安装系统依赖（如需）
RUN apt-get update && apt-get install -y --no-install-recommends \
    ca-certificates \
    && rm -rf /var/lib/apt/lists/*

# 复制依赖文件并安装 Python 依赖
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 复制应用代码
COPY main.py ./

# 复制环境变量示例（不包含真实 token）
COPY .env.example .env.example

# 以非 root 用户运行（安全最佳实践）
RUN useradd --create-user --shell /bin/bash botuser && chown -R botuser:botuser /app
USER botuser

# 暴露端口（Discord Bot 不需要，但保留供扩展）
EXPOSE 8080

# 启动机器人
CMD ["python", "main.py"]