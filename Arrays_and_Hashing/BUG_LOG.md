# Bug & Pattern Log

## Day 1 - Arrays & Hashing
- **Contains Duplicate:** Used a `set()` for O(1) lookups instead of nested loops (O(n^2)).
- **Valid Anagram:** Compared character frequency counts using a dictionary (`dict`).
  1. Use `>=` instead of `>` when skipping duplicate numbers.
  2. Check `i >= 0` (not `i > 0`) because index 0 is valid.
  3. Modify lists in-place using swaps or slice assignment (`nums[i:] = ...`).
