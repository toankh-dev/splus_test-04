#!/usr/bin/env bash
# プロジェクトの公開関数を読み込み、インストール済み環境から起動できることを確認します。
set -euo pipefail
cd "$(dirname "$0")"

python -c '
from SRC.support_test_debugging import (
    GetDebuggingTemporaryResult,
    GetMockTestingTemporaryResult,
    GetTestingTemporaryResult,
)

for result in (
    GetTestingTemporaryResult(),
    GetDebuggingTemporaryResult(),
    GetMockTestingTemporaryResult(),
):
    print(result)
'
