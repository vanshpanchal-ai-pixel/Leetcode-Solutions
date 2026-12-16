class Solution(object):
    def longestSubarray(self, nums):
        n = len(nums)
        if n <= 2:
            return n

        inc_end = [1] * n
        inc_start = [1] * n

        for i in range(1, n):
            if nums[i] >= nums[i - 1]:
                inc_end[i] = inc_end[i - 1] + 1

        for i in range(n - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                inc_start[i] = inc_start[i + 1] + 1

        ans = 0
        for i in range(n):
            left = inc_end[i - 1] if i > 0 else 0
            right = inc_start[i + 1] if i < n - 1 else 0

            if left and right and nums[i - 1] > nums[i + 1]:
                ans = max(ans, left + 1, right + 1)
            else:
                ans = max(ans, left + 1 + right)

        return ans