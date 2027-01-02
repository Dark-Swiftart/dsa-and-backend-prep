#Bug & Pattern Log

## Day 4 - Two Pointers
- **Valid Palindrome :** Strip other characters which aren't alphanumeric, like '?'.
   1. Use .upper() to capitalize whole string as .capitalize() capitalizes only first character.
   2. Handle empty lists carefully so that no index error arises while initializing the two pointers.

## Day 5 - Two Pointers
- **Two Integer sum II :** Complexity - Time : O(n), Space : O(1)
- **3 Sum :** Remember to add duplicate skips.

## Day 6 - Two Pointers
- **Container With Most Water :** Move the shorter pointer (if any), as the height which is taken, is of the shorter one. Moving the taller bar shrinks the width          while the water height stays capped by the shorter bar, so no skipped pair can ever beat the current area.
- **Trapping Rainwater :** Time (O(n)): Avoid max(height[:i]) inside loops—repeated slicing makes it O(n²).
      1. Space (O(1)): Move left and right inward with running lm and rm; process whichever pointer is shorter since it sets the water cap.
