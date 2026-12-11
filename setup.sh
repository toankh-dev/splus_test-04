#!/usr/bin/env bash
# 設計IRから生成: 依存関係をインストールし、テストスイートを実行します。
# SETUP_ONLY=1 を付けるとインストールだけを行います(サンドボックスは最初に1回これを実行します)。
set -euo pipefail
cd "$(dirname "$0")"
python -m pip install --quiet --upgrade pip
python -m pip install --quiet -r requirements.txt
python -m pip install --quiet -r requirements-dev.txt
if [ "${SETUP_ONLY:-0}" = "1" ]; then
  echo "setup finished"
  exit 0
fi
python -m pytest -q
