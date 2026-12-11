#!/usr/bin/env bash
# 実装済みの一時処理クラスを起動確認するスクリプトです。
set -euo pipefail
cd "$(dirname "$0")"
python - <<'PY'
from SRC.execute_temporary_processing import (
    ExecuteDebugTemporaryProcessing,
    ExecuteMockTestTemporaryProcessing,
    ExecuteTestTemporaryProcessing,
)

for processing in (
    ExecuteTestTemporaryProcessing(),
    ExecuteDebugTemporaryProcessing(),
    ExecuteMockTestTemporaryProcessing(),
):
    print(processing.run())
PY
