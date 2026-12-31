# Arrays & Hashing — Core Pattern Summary

1. **Use a `set()` for O(1) existence checks:** Whenever you only need to check *"Have I seen this element before?"* (e.g., *Contains Duplicate*, *Longest Consecutive Sequence*), a `set` replaces O(n²) nested loops with O(n) time.
2. **Use a `dict` (Hash Map) for indices or frequencies:** Map `value -> index` when tracking positions (*Two Sum*), or `value -> count` when comparing frequencies (*Valid Anagram*, *Top K Frequent Elements*).
3. **Use immutable `tuple` keys for grouping:** Python lists cannot be dictionary keys, so convert character frequency arrays or sorted strings into a `tuple` (e.g., *Group Anagrams*).
4. **Use Prefix & Suffix passes to avoid division or nested scans:** Precomputing running left-to-right and right-to-left results solves problems like *Product of Array Except Self* in O(n) time.
5. **Track 2D grid constraints with `(row, col)` box keys:** In grid problems (*Valid Sudoku*), validate rows, columns, and `(r // 3, c // 3)` sub-boxes simultaneously using hash sets.
