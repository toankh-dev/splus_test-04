#!/usr/bin/env bash
# 外部インターフェースを持たないプロジェクトの起動スモークを実行します。
set -euo pipefail
cd "$(dirname "$0")"

python - <<'PY'
from SRC.execute_temporary_processing import (
    ExecuteDebugTemporaryProcessing,
    ExecuteTestTemporaryProcessing,
)

print(ExecuteTestTemporaryProcessing().run())
print(ExecuteDebugTemporaryProcessing().run())
PY
