"""support_test_debugging の固定結果関数を検証するテスト。"""

from SRC.support_test_debugging import (
    GetDebuggingTemporaryResult,
    GetMockTestingTemporaryResult,
    GetTestingTemporaryResult,
)


def test_get_testing_temporary_result_returns_a_fixed_string() -> None:
    """テスト用の一時結果が固定された文字列であることを確認する。"""
    first_result = GetTestingTemporaryResult()
    second_result = GetTestingTemporaryResult()

    assert isinstance(first_result, str)
    assert second_result == first_result


def test_get_debugging_temporary_result_returns_a_fixed_string() -> None:
    """デバッグ用の一時結果が固定された文字列であることを確認する。"""
    first_result = GetDebuggingTemporaryResult()
    second_result = GetDebuggingTemporaryResult()

    assert isinstance(first_result, str)
    assert second_result == first_result


def test_get_mock_testing_temporary_result_returns_a_fixed_string() -> None:
    """モックテスト用の一時結果が固定された文字列であることを確認する。"""
    first_result = GetMockTestingTemporaryResult()
    second_result = GetMockTestingTemporaryResult()

    assert isinstance(first_result, str)
    assert second_result == first_result
