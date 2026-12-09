
class Solution(object):
    def matchReplacement(self, s, sub, mappings):
        mp = {}

        for old, new in mappings:
            if old not in mp:
                mp[old] = set()
            mp[old].add(new)

        m = len(sub)
        n = len(s)

        for i in range(n - m + 1):
            j = 0

            while j < m:
                if s[i + j] == sub[j]:
                    j += 1

                elif sub[j] in mp and s[i + j] in mp[sub[j]]:
                    j += 1

                else:
                    break

            if j == m:
                return True

        return False
