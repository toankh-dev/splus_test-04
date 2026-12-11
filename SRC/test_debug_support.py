"""test_debug_support: 設計書(設計IR)から作られたスタブ。メソッドの本体は実装されていません。"""
from __future__ import annotations



# design-id: CLS-001
class TempModule:
    """テスト確認用の固定文字列を提供する。"""

    # design-id: CLS-001.MTH-01
    def TempModule_run(self) -> str:
        """「temp for testing」という固定文字列を返す。

1. [応答] テスト確認用の固定文字列を返す。

        戻り値: str
        """
        raise NotImplementedError("CLS-001.MTH-01")



# design-id: CLS-002
class TempModule2:
    """デバッグ確認用の固定文字列を提供する。"""

    # design-id: CLS-002.MTH-01
    def TempModule2_run(self) -> str:
        """「temp for debugging」という固定文字列を返す。

1. [応答] デバッグ確認用の固定文字列を返す。

        戻り値: str
        """
        raise NotImplementedError("CLS-002.MTH-01")



# design-id: CLS-003
class TempModule3:
    """モックテスト用の固定文字列を提供する。"""

    # design-id: CLS-003.MTH-01
    def TempModule3_run(self) -> str:
        """「temp for mock test」という固定文字列を返す。

1. [応答] モックテスト用の固定文字列を返す。

        戻り値: str
        """
        raise NotImplementedError("CLS-003.MTH-01")
