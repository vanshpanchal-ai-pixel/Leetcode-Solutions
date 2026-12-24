# LeetCode 319 – Bulb Switcher

**Difficulty:** Medium  
**Topic:** Math, Number Theory  
**Approach:** Perfect Squares

### 💡 Intuition

Initially, all bulbs are OFF. In each round, we toggle bulbs at positions divisible by the current round number.

A bulb at position `k` gets toggled once for every divisor of `k`.

- If the number of divisors is even, the bulb ends up OFF.
- If the number of divisors is odd, the bulb ends up ON.

Normally, divisors occur in pairs. For example:

- `6 = (1, 6), (2, 3)` → 4 factors (even).
- `9 = (1, 9), (3, 3)` → 3 factors (odd).

**Key Observation:** Only perfect squares have an odd number of divisors because their square root pairs with itself.

### 🚀 Optimized Approach

Instead of simulating every round and toggling every bulb, we simply count the perfect squares between `1` and `n`.

The number of perfect squares less than or equal to `n` is:

\[
Answer = \lfloor\sqrt{n}\rfloor
\]

### Python Solution

```python
class Solution(object):
    def bulbSwitch(self, n):
        return int(n ** 0.5)
```

### Complexity Analysis

- **Time Complexity:** O(1) – Only one square-root calculation.
- **Space Complexity:** O(1) – No additional array or data structure required.

### Example

**Input:** `n = 30`

Perfect squares:

`1, 4, 9, 16, 25`

There are 5 perfect squares.

**Output:** `5`

### 🧠 Key Learning

A problem that initially looks like an array simulation can sometimes be optimized using mathematical observations.

**Remember:** Perfect squares are the only positive integers with an odd number of factors.
