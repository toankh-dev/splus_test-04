#!/usr/bin/env bash
# 依存関係をインストールし、テストスイートを実行します。
# SETUP_ONLY=1 を付けるとインストールだけを行います。
set -euo pipefail
cd "$(dirname "$0")"
python -m pip install --quiet --upgrade pip
python -m pip install --quiet -r requirements-dev.txt
if [ "${SETUP_ONLY:-0}" = "1" ]; then
  echo "setup finished"
  exit 0
fi
python -m pytest -q
