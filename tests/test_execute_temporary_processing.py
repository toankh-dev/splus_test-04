"""一時処理クラスの設計仕様を検証するテスト。"""

from SRC.execute_temporary_processing import (
    ExecuteDebugTemporaryProcessing,
    ExecuteTestTemporaryProcessing,
)


def test_execute_test_temporary_processing_run_returns_fixed_string() -> None:
    """テスト用一時処理の結果が文字列で、呼び出しごとに固定されることを確認する。"""
    first_processor = ExecuteTestTemporaryProcessing()
    second_processor = ExecuteTestTemporaryProcessing()

    first_result = first_processor.run()
    second_result = second_processor.run()

    assert isinstance(first_result, str)
    assert first_result == second_result


def test_execute_debug_temporary_processing_run_returns_fixed_string() -> None:
    """デバッグ用一時処理の結果が文字列で、呼び出しごとに固定されることを確認する。"""
    first_processor = ExecuteDebugTemporaryProcessing()
    second_processor = ExecuteDebugTemporaryProcessing()

    first_result = first_processor.run()
    second_result = second_processor.run()

    assert isinstance(first_result, str)
    assert first_result == second_result
