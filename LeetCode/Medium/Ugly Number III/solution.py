
class Solution(object):
    def nthUglyNumber(self, n, a, b, c):
        """
        :type n: int
        :type a: int
        :type b: int
        :type c: int
        :rtype: int
        """
        # ans=[]

        # for i in range(1, n * min(a, b, c) + 1):
        #     if i%a == 0 or i%b == 0 or i%c == 0:
        #         ans.append(i)

        #         if len(ans) == n:
        #             break

        # return ans[n-1]

        def lcm(x,y):
            p=x
            q=y
            while q:
                p,q=q,p%q
            return x*y//p
        ab=lcm(a,b)
        bc=lcm(b,c)
        ac=lcm(a,c)
        abc=lcm(ab,c)
        low=1
        high=n*min(a,b,c)
        while low<high:
            mid=(low+high)//2
            count=mid//a+mid//b+mid//c
            count-=mid//ab+mid//bc+mid//ac
            count+=mid//abc
            if count<n:
                low=mid+1
            else:
                high=mid
        return low
        




        