class Solution:
    def toggleLightBulbs(self, bulbs: List[int]) -> List[int]:
        cnt = [0] * 101
        res = []

        for b in bulbs:
            cnt[b] ^= 1

        for i in range(1, 101):
            if cnt[i] == 1:
                res.append(i)

        return res