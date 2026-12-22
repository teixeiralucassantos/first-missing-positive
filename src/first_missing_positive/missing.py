"""Finding the smallest missing positive integer in an unsorted
array, built from scratch in O(n) time and O(1) extra space via
in-place "cyclic placement": the answer is always in the range
[1, n+1] for an array of length n, which is what makes it possible
to use the array itself as a lookup table indexed by value, with
no auxiliary set or sort needed."""

from __future__ import annotations

__all__ = ["first_missing_positive"]


def first_missing_positive(numbers: list[int]) -> int:
    """Returns the smallest positive integer not present in
    `numbers`.

    The answer can never exceed `n + 1` for an array of `n`
    elements: in the best case `[1, 2, ..., n]` is entirely
    present and the answer is `n + 1`, and no larger answer is
    ever possible since there are only `n` values to place. This
    bounds the search space enough that each value `v` in
    `1..n` can be parked at index `v - 1` by repeatedly swapping
    it there - after this placement pass, scanning for the first
    index `i` where `numbers[i] != i + 1` finds the answer
    directly, since that gap is exactly the smallest missing
    positive integer.

    The placement pass mutates `numbers` in place; values outside
    `1..n` (non-positive, or too large to ever be the answer) are
    simply left wherever they land, since they can never be part
    of a valid placement and ignoring them costs nothing.
    """
    n = len(numbers)

    for i in range(n):
        while 1 <= numbers[i] <= n and numbers[numbers[i] - 1] != numbers[i]:
            target = numbers[i] - 1
            numbers[i], numbers[target] = numbers[target], numbers[i]

    for i in range(n):
        if numbers[i] != i + 1:
            return i + 1

    return n + 1
