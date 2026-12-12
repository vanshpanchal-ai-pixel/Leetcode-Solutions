class Solution(object):
    def maxProduct(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        a = b = 0
        for num in nums:
            if abs(num) > abs(a):
                b = a
                a = num

            elif abs(num) > abs(b):
                b = num

        product = abs(a * b * 100000)

        return product