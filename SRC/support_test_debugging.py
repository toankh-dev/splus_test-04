"""テスト・デバッグ用の固定された一時結果を提供する。"""
from __future__ import annotations


# design-id: FNC-001
def GetTestingTemporaryResult() -> str:
    """テスト用の固定された一時結果を返す。

1. [応答] テスト用の固定値を返す。

    戻り値: str
    """
    return "Testing temporary result"


# design-id: FNC-002
def GetDebuggingTemporaryResult() -> str:
    """デバッグ用の固定された一時結果を返す。

1. [応答] デバッグ用の固定値を返す。

    戻り値: str
    """
    return "Debugging temporary result"


# design-id: FNC-003
def GetMockTestingTemporaryResult() -> str:
    """モックテスト用の固定された一時結果を返す。

1. [応答] モックテスト用の固定値を返す。

    戻り値: str
    """
    return "Mock testing temporary result"
