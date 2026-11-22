# 基础镜像
FROM ubuntu:26.04

# 维护者信息
LABEL maintainer="myov"

# 暴露 22(SSH) 和 80(HTTP) 端口
EXPOSE 22 80

# 容器启动后保持运行状态
CMD ["tail", "-f", "/dev/null"]
