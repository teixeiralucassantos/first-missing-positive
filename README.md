# first-missing-positive

Finding the smallest missing positive integer in an unsorted
array, built entirely from scratch in O(n) time and O(1) extra
space via in-place cyclic placement.

## Decisions worth knowing

- **The answer can never exceed `n + 1` for an array of `n`
  elements** - in the best case `[1, 2, ..., n]` is entirely
  present, giving an answer of `n + 1`, and no larger answer is
  ever possible since there are only `n` values to place. This
  bound is what makes it safe to use the array itself as a lookup
  table indexed by value, with no auxiliary set needed.
- **Each value `v` in the range `1..n` is parked at index `v - 1`
  by repeatedly swapping it into place** - after this pass,
  scanning for the first index `i` where `numbers[i] != i + 1`
  finds the answer directly, since that gap is exactly the
  smallest missing positive integer.
- **Values outside `1..n` (non-positive, zero, or too large to
  ever be the answer) are simply left wherever they land** -
  they can never be part of a valid placement, so there is no
  need to filter them out separately; the placement loop's own
  bounds check (`1 <= numbers[i] <= n`) naturally skips them.
- **This achieves true O(1) extra space** (beyond the input array
  itself, which is mutated in place) - the more obvious
  approaches (sorting, or using a `set`) cost O(log n) or O(n)
  extra space respectively.

## Usage

```python
from first_missing_positive import first_missing_positive

first_missing_positive([1, 2, 0])      # 3
first_missing_positive([3, 4, -1, 1])  # 2
first_missing_positive([7, 8, 9])      # 1
```

## Tests

`pytest` (9 tests) plus an end-to-end demo: a scrambled-ticket-
queue first-available-number scenario, edge cases (no positives,
a complete run, an empty list, duplicates), and 200 random lists
matched against an independent set-based reference.

- `test_many_random_lists_match_a_set_based_reference` is the
  strongest available correctness check - confirming the in-place
  placement pass finds the same answer as a straightforward
  set-membership scan, across many random lists including
  negatives, duplicates, and out-of-range values.

## Known limitations

- Mutates its input array in place as part of the placement pass;
  a caller needing to preserve the original array must pass a
  copy, as the test suite itself does (`list(numbers)`).
- Only meaningful for integer inputs; the "park value `v` at index
  `v - 1`" trick has no equivalent for floats or other types.
