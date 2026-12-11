# 設計IRから生成: 依存関係をインストールし、テストスイートを実行します。
# -SetupOnly を付けるとインストールだけを行います。
param([switch]$SetupOnly)
$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot
python -m pip install --quiet --upgrade pip
python -m pip install --quiet -r requirements-dev.txt
if ($SetupOnly) { Write-Host "setup finished"; exit 0 }
python -m pytest -q
