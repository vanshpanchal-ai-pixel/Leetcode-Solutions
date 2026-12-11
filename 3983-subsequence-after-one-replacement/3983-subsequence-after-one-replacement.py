
class Solution(object):
    def canMakeSubsequence(self, s, t):
        n = len(s)
        m = len(t)

        if n > m:
            return False

        left = [0] * (n + 1)
        right = [0] * (n + 1)

        # Earliest positions for matching prefixes
        j = 0

        for i in range(n):
            while j < m and s[i] != t[j]:
                j += 1

            if j == m:
                left[i + 1] = m + 1
            else:
                j += 1
                left[i + 1] = j

        # Latest positions for matching suffixes
        j = m - 1
        right[n] = m

        for i in range(n - 1, -1, -1):
            while j >= 0 and s[i] != t[j]:
                j -= 1

            if j < 0:
                right[i] = -1
            else:
                right[i] = j
                j -= 1

        # Try replacing each character of s
        for i in range(n):
            if left[i] < right[i + 1]:
                return True

        return False
