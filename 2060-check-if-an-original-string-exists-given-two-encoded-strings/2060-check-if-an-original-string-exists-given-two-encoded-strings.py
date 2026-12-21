class Solution(object):
    def possiblyEquals(self, s1, s2):
        n, m = len(s1), len(s2)
        memo = {}

        def dp(i, j, diff):
            key = (i, j, diff)
            if key in memo:
                return memo[key]

            if i == n and j == m:
                res = diff == 0
            elif i < n and s1[i].isdigit():
                res = False
                num = 0
                for k in range(i, min(i + 3, n)):
                    if not s1[k].isdigit():
                        break
                    num = num * 10 + int(s1[k])
                    if dp(k + 1, j, diff + num):
                        res = True
                        break
            elif j < m and s2[j].isdigit():
                res = False
                num = 0
                for k in range(j, min(j + 3, m)):
                    if not s2[k].isdigit():
                        break
                    num = num * 10 + int(s2[k])
                    if dp(i, k + 1, diff - num):
                        res = True
                        break
            elif diff == 0:
                res = i < n and j < m and s1[i] == s2[j] and dp(i + 1, j + 1, 0)
            elif diff > 0:
                res = j < m and dp(i, j + 1, diff - 1)
            else:
                res = i < n and dp(i + 1, j, diff + 1)

            memo[key] = res
            return res

        return dp(0, 0, 0)