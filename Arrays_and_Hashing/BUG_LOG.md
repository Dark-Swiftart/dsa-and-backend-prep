# Bug & Pattern Log

## Day 1 - Arrays & Hashing
- **Contains Duplicate:** Used a `set()` for O(1) lookups instead of nested loops (O(n^2)).
- **Valid Anagram:** Compared character frequency counts using a dictionary (`dict`).
  1. Use `>=` instead of `>` when skipping duplicate numbers.
  2. Check `i >= 0` (not `i > 0`) because index 0 is valid.
  3. Modify lists in-place using swaps or slice assignment (`nums[i:] = ...`).

## Day 2 - Arrays & Hashing
- **group anagrams:** Unhashable dictionary keys: Tried using a mutable list count = [0] * 26 directly as a dictionary key instead of converting it to tuple(count).
    • defaultdict(list) (or if key not in d:) groups matching items into sublists cleanly, and how .extend() differs from .append() when combining lists.

- **Top K Frequent Elements:** learnt using :"sorted(d, key=d.get, reverse=True)"
    1. using first approach= tc=nlogn and sc=O(n)
    2. using bucket sort approach, tc=O(n)

## Day 3 - Arrays & Hashing
- **Products of Array Except Self:** we can't multiply two lists.
    1. *Empty vs Pre-allocated list :* Use '.append()' when filling in an empty list (left to right); pre-allocate '[1}*len' when assigning by index or filling             backward.
- **Encode and Decode Strings :** while using replace method on string, store value in different container if need to refer it in future.
- **Valid Sudoku :** using 'defaultdict(set)' method to create a dictionary.'defaultdict(default_factory)' method- Using this method, Python won't raise a KeyError            if you try to access or add to a key that doesn't exist yet. defaultdict(set)- Automatically creates a brand-new empty set() the very first time you                access a missing key.
  NOTE: 1. Both methods are accessed using Python's built-in 'collections' module.
        2. default_factory- a callable(like a type or a function without paranthesis) that tells Python what kind of empty value to generate whenever a new key is             accessed. If we don't pass anything, Python sets it to None, making it behave like a regular dict.
        3. defaultdict_name[key].add() - To add values.
## Day 4 - Arrays & Hashing
- **Longest consecutive sequence :** No need to initialize dictionary with defaultdict(set) method as dic keys are already unique and increasing the value count of
    each key will become complex. Simply initialize as d={}.
    1. Remember to do nums=set(nums) as this will help avoid TLE error and overall search complexity will never exceed O(n).
