"""execute_temporary_processing: 設計書(設計IR)から作られたスタブ。メソッドの本体は実装されていません。"""
from __future__ import annotations



# design-id: CLS-001
class ExecuteTestTemporaryProcessing:
    """テスト用の一時処理を実行する。"""

    # design-id: CLS-001.MTH-01
    def ExecuteTestTemporaryProcessing_run(self) -> str:
        """テスト用の一時処理を実行し、「temp for testing」という結果を返す。

1. [処理] テスト用の一時処理を実行する。

        戻り値: str
        """
        raise NotImplementedError("CLS-001.MTH-01")



# design-id: CLS-002
class ExecuteDebugTemporaryProcessing:
    """デバッグ用の一時処理を実行する。"""

    # design-id: CLS-002.MTH-01
    def ExecuteDebugTemporaryProcessing_run(self) -> str:
        """デバッグ用の一時処理を実行し、「temp for debugging」という結果を返す。

1. [処理] デバッグ用の一時処理を実行する。

        戻り値: str
        """
        raise NotImplementedError("CLS-002.MTH-01")



# design-id: CLS-003
class ExecuteMockTestTemporaryProcessing:
    """モックテスト用の一時処理を実行する。"""

    # design-id: CLS-003.MTH-01
    def ExecuteMockTestTemporaryProcessing_run(self) -> str:
        """モックテスト用の一時処理を実行し、「temp for mock test」という結果を返す。

1. [処理] モックテスト用の一時処理を実行する。

        戻り値: str
        """
        raise NotImplementedError("CLS-003.MTH-01")
