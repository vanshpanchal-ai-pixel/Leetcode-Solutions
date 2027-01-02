class Solution(object):
    def secondHighest(self, s):
        """
        :type s: str
        :rtype: int
        """
        s1 = set()
        for ch in s:
            if ch >= 'a' and ch <= 'z':
                continue
            else:
                s1.add(int(ch))
        s2 = sorted(s1) 
        n = len(s2)
        if n < 2:
            return -1

        else:
            return s2[-2]