class Solution(object):
    def kthDistinct(self, arr, k):
        """
        :type arr: List[str]
        :type k: int
        :rtype: str
        """
        freq = {}

        for s in arr:
            if s in freq:
                freq[s] += 1
            else:
                freq[s] = 1

        for s in arr:
            if freq[s] == 1:
                k -= 1
                if k == 0:
                    return s
            else:
                continue
        return ""