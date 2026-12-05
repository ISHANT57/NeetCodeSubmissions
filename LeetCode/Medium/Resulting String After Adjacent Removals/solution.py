class Solution(object):
    def resultingString(self, s):
        """
        :type s: str
        :rtype: str
        """
        stack=[]

        for ch in s:
            if stack and abs(ord(stack[-1]) - ord(ch)) in (1, 25):
                stack.pop()
            else:
                stack.append(ch)

        return "".join(stack)
        