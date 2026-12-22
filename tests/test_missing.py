import random

from first_missing_positive import first_missing_positive


def _brute_force(numbers):
    values = set(numbers)
    candidate = 1
    while candidate in values:
        candidate += 1
    return candidate


class TestFirstMissingPositive:
    def test_a_small_gap(self):
        assert first_missing_positive([1, 2, 0]) == 3

    def test_a_gap_with_negatives_present(self):
        assert first_missing_positive([3, 4, -1, 1]) == 2

    def test_no_small_positive_numbers_at_all(self):
        assert first_missing_positive([7, 8, 9, 11, 12]) == 1

    def test_an_empty_list(self):
        assert first_missing_positive([]) == 1

    def test_a_complete_run_answers_one_past_the_end(self):
        assert first_missing_positive([1, 2, 3]) == 4

    def test_a_single_element_equal_to_one(self):
        assert first_missing_positive([1]) == 2

    def test_a_single_element_not_equal_to_one(self):
        assert first_missing_positive([2]) == 1

    def test_duplicates_do_not_confuse_the_placement_pass(self):
        assert first_missing_positive([1, 1, 2, 2]) == 3


class TestRandomStressAgainstBruteForce:
    def test_many_random_lists_match_a_set_based_reference(self):
        """The core correctness property: the in-place cyclic-
        placement approach must find the same answer as a simple
        set-membership scan starting from 1 - confirming the
        placement pass correctly identifies the first positional
        gap after rearranging, across many random lists including
        negatives, duplicates, and out-of-range values."""
        rng = random.Random(1)
        for _ in range(200):
            n = rng.randint(0, 15)
            numbers = [rng.randint(-20, 20) for _ in range(n)]
            assert first_missing_positive(list(numbers)) == _brute_force(numbers)
