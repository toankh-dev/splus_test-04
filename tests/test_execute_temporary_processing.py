"""一時処理クラスの仕様を検証するテスト。"""

from SRC.execute_temporary_processing import (
    ExecuteDebugTemporaryProcessing,
    ExecuteMockTestTemporaryProcessing,
    ExecuteTestTemporaryProcessing,
)


def test_execute_test_temporary_processing_run() -> None:
    """テスト用一時処理が指定された結果を返すことを確認する。"""
    assert ExecuteTestTemporaryProcessing().run() == "temp for testing"


def test_execute_debug_temporary_processing_run() -> None:
    """デバッグ用一時処理が指定された結果を返すことを確認する。"""
    assert ExecuteDebugTemporaryProcessing().run() == "temp for debugging"


def test_execute_mock_test_temporary_processing_run() -> None:
    """モックテスト用一時処理が指定された結果を返すことを確認する。"""
    assert ExecuteMockTestTemporaryProcessing().run() == "temp for mock test"
