"""support_test_debugging: 設計書(設計IR)から作られたスタブ。メソッドの本体は実装されていません。"""
from __future__ import annotations



# design-id: FNC-001
def GetTestingTemporaryResult() -> str:
    """テスト用の固定された一時結果を返す。

1. [応答] テスト用の固定値を返す。

    戻り値: str
    """
    raise NotImplementedError("FNC-001")


# design-id: FNC-002
def GetDebuggingTemporaryResult() -> str:
    """デバッグ用の固定された一時結果を返す。

1. [応答] デバッグ用の固定値を返す。

    戻り値: str
    """
    raise NotImplementedError("FNC-002")


# design-id: FNC-003
def GetMockTestingTemporaryResult() -> str:
    """モックテスト用の固定された一時結果を返す。

1. [応答] モックテスト用の固定値を返す。

    戻り値: str
    """
    raise NotImplementedError("FNC-003")
