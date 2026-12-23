class Solution(object):
    def appealSum(self, s):
        """
        :type s: str
        :rtype: int
        """
        last = {}
        total = 0
        for i, ch in enumerate(s):
            total += (i - last.get(ch, -1)) * (len(s) - i)
            last[ch] = i
        return total