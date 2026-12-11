"""test_debug_support の設計仕様を検証するテスト。"""

from SRC.test_debug_support import TempModule, TempModule2, TempModule3


def test_temp_module_run_returns_testing_message() -> None:
    """TempModule.run がテスト確認用の文字列を返すことを検証する。"""
    assert TempModule().run() == "temp for testing"


def test_temp_module2_run_returns_debugging_message() -> None:
    """TempModule2.run がデバッグ確認用の文字列を返すことを検証する。"""
    assert TempModule2().run() == "temp for debugging"


def test_temp_module3_run_returns_mock_test_message() -> None:
    """TempModule3.run がモックテスト用の文字列を返すことを検証する。"""
    assert TempModule3().run() == "temp for mock test"
