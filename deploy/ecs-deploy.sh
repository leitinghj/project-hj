#!/usr/bin/env bash
# CrossCheck 华为云 ECS 一键部署脚本
# 用法：sudo bash deploy/ecs-deploy.sh
set -euo pipefail

REPO="https://github.com/leitinghj/project-hj.git"
DIR="/opt/crosscheck"
DEFAULT_URL="https://api.modelarts-maas.com/v2/chat/completions"

echo "=========================================="
echo " CrossCheck ECS 部署"
echo "=========================================="

read -r -p "MaaS API 地址（直接回车使用默认）: " MAAS_URL
MAAS_URL="${MAAS_URL:-$DEFAULT_URL}"
read -r -s -p "粘贴 MaaS API Key（输入不显示）: " MAAS_KEY
echo
read -r -p "MaaS 模型名（回车默认 DeepSeek-V4.1-Flash-1017）: " MAAS_MODEL
MAAS_MODEL="${MAAS_MODEL:-DeepSeek-V4.1-Flash-1017}"

if [ -z "$MAAS_KEY" ]; then
  echo "错误：没有输入 API Key"
  exit 1
fi

export AI_JUDGE_MODE=maas
export MAAS_API_URL="$MAAS_URL"
export MAAS_API_KEY="$MAAS_KEY"
export MAAS_MODEL="$MAAS_MODEL"

if ! command -v git >/dev/null 2>&1 || ! command -v docker >/dev/null 2>&1; then
  echo "安装 git 与 docker..."
  apt-get update
  apt-get install -y git docker.io docker-compose-plugin || apt-get install -y git docker.io docker-compose
  systemctl enable --now docker
fi

if docker compose version >/dev/null 2>&1; then
  COMPOSE="docker compose"
else
  COMPOSE="docker-compose"
fi

if [ -d "$DIR/.git" ]; then
  git -C "$DIR" pull --ff-only
else
  git clone "$REPO" "$DIR"
fi

cd "$DIR"
echo "构建并启动服务..."
$COMPOSE -f deploy/docker-compose.yml up -d --build

echo ""
echo "部署完成。访问地址：http://<本机公网IP>:3000"
echo "健康检查：http://<本机公网IP>:3000/api/health"
echo "注意：需在华为云安全组放行 TCP 3000。"