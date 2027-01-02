class Solution:
    def secondHighest(self, s: str) -> int:
        first=second=-1

        for i in s:
            if i.isdigit():
                curr=int(i)

                if curr>first:
                    second=first
                    first=curr

                
                elif curr<first and curr>second:
                    second=curr
        
        return second

        