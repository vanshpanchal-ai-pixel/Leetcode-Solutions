class Solution(object):
    def subArrayRanges(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        def sum_of_max(arr):
            n = len(arr)
            left = [-1] * n
            right = [n] * n
            stack = []
            for i in range(n):
                while stack and arr[stack[-1]] < arr[i]:
                    right[stack.pop()] = i
                if stack:
                    left[i] = stack[-1]
                stack.append(i)
            return sum(arr[i] * (i - left[i]) * (right[i] - i) for i in range(n))

        return sum_of_max(nums) + sum_of_max([-x for x in nums])