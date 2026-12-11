"""一時処理を実行するクラスを提供する。"""
from __future__ import annotations


# design-id: CLS-001
class ExecuteTestTemporaryProcessing:
    """テスト用の一時処理を実行する。"""

    # design-id: CLS-001.MTH-01
    def run(self) -> str:
        """テスト用の一時処理を実行し、結果を返す。

        戻り値: str
        """
        return "temp for testing"


# design-id: CLS-002
class ExecuteDebugTemporaryProcessing:
    """デバッグ用の一時処理を実行する。"""

    # design-id: CLS-002.MTH-01
    def run(self) -> str:
        """デバッグ用の一時処理を実行し、結果を返す。

        戻り値: str
        """
        return "temp for debugging"


# design-id: CLS-003
class ExecuteMockTestTemporaryProcessing:
    """モックテスト用の一時処理を実行する。"""

    # design-id: CLS-003.MTH-01
    def run(self) -> str:
        """モックテスト用の一時処理を実行し、結果を返す。

        戻り値: str
        """
        return "temp for mock test"
