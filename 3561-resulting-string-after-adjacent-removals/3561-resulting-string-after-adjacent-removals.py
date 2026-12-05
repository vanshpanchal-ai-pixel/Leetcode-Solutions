class Solution(object):
    def resultingString(self, s):
        """
        :type s: str
        :rtype: str
        """
        stack = []

        for i in range(len(s)):
            ch = s[i]
            if len(stack) == 0:
                stack.append(ch)

            else :
                prev = stack[-1]

                if (abs(ord(ch) - ord(prev)) == 1) or (ch == 'a' and prev == 'z') or (ch == 'z' and prev == 'a'):
                    stack.pop()

                else :
                    stack.append(ch)

        return ''.join(stack)