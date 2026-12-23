class Solution:
    def letterCombinations(self, digits: str) -> list[str]:

        if len(digits) == 0:
            return []

        dict1 = {
            "2": "abc",
            "3": "def",
            "4": "ghi",
            "5": "jkl",
            "6": "mno",
            "7": "pqrs",
            "8": "tuv",
            "9": "wxyz"
        }

        res = []
        curr = []

        def solve(idx):

            if idx == len(digits):
                res.append("".join(curr))
                return

            ch = digits[idx]
            s = dict1[ch]

            for i in range(len(s)):
                curr.append(s[i])

                solve(idx + 1)

                curr.pop()

        solve(0)

        return res