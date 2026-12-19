class Solution:
    def arrayStringsAreEqual(self, word1: list[str], word2: list[str]) -> bool:

        res1="".join(word1)
        res2="".join(word2)

        return res1==res2
        