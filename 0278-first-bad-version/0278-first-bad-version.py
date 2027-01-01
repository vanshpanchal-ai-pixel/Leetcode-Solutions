# The isBadVersion API is already defined for you.
# @param version, an integer
# @return a bool
# def isBadVersion(version):

class Solution(object):
    def firstBadVersion(self, n):
        """
        :type n: int
        :rtype: int
        """
        st = 1
        end = n
        mid = (st + end) // 2

        while st < end:
            mid = (st + end) // 2
            if not isBadVersion(mid):
                st = mid + 1

            else:
                end = mid

        return st