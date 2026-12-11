#!/usr/bin/env bash
# アプリケーションインターフェースがないため、公開モジュールの起動確認を行います。
set -euo pipefail
cd "$(dirname "$0")"

python - <<'PY'
from SRC.test_debug_support import TempModule, TempModule2, TempModule3

for module in (TempModule(), TempModule2(), TempModule3()):
    print(module.run())
PY
