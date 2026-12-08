class Solution(object):
    def minimumAverageDifference(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n=len(nums)
        curr1 = []
        curr2 = [0] * n
        prev = 0
        nxt = 0
        for i in range(n):
            prev += nums[i]
            curr1.append(prev//(i + 1))
        
        for j in range(n - 1, 0, -1):
            nxt += nums[j]
            curr2[j - 1] = nxt // (n - j)
        
        mini = float("inf")
        ans = 0

        for i in range(n):
            diff = abs(curr1[i] - curr2[i])

            if diff < mini:
                mini = diff
                ans = i

        return ans
        
        for j in range(len(final)):
            if final[i]<mini:
                mini=final[i]
        
        return mini


