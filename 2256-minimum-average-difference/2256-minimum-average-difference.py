class Solution(object):
    def minimumAverageDifference(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)
        left_sum = 0
        right_sum = 0
        total_sum = sum(nums)
        min_diff = float('inf')
        min_idx = 0

        for i in range(n):
            
            left_sum += nums[i]
            right_sum = total_sum - left_sum


            left_avg = left_sum // (i + 1)
            if i == n - 1:
                right_avg = 0
            else:
                right_avg = right_sum // (n - i - 1)
            diff = abs(left_avg - right_avg)

            if diff < min_diff :
                min_diff = diff
                min_idx = i

        return min_idx