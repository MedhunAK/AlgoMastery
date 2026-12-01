import pytest

from problems.easy.p024_merge_k_sorted_lists import merge_k_sorted_lists

def test_merge_k_sorted_lists_examples():
    assert merge_k_sorted_lists([[1, 4, 5], [1, 3, 4], [2, 6]]) == [1, 1, 2, 3, 4, 4, 5, 6]

def test_merge_k_sorted_lists_extra_cases():
    assert merge_k_sorted_lists([]) == []

    assert merge_k_sorted_lists([[]]) == []

    assert merge_k_sorted_lists([[1, 2, 3]]) == [1, 2, 3]

    assert merge_k_sorted_lists([[5, 6], [1, 2]]) == [1, 2, 5, 6]

    assert merge_k_sorted_lists([[-3, -1], [-2, 0]]) == [-3, -2, -1, 0]

    assert merge_k_sorted_lists([[1], [1], [1]]) == [1, 1, 1]

    assert merge_k_sorted_lists([[], [2, 4], [], [1, 3]]) == [1, 2, 3, 4]

    assert merge_k_sorted_lists([[10, 20], [30, 40]]) == [10, 20, 30, 40]
