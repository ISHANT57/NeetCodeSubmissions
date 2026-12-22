class Solution:
    def minDeletion(self, s: str, k: int) -> int:

        freq={}
        for i in s:
            if i in freq:
                freq[i]+=1
            
            else:
                freq[i]=1
        
        arr=sorted(freq.values())

        count=0
        for i in range(len(arr)-k):
            count+=arr[i]
        
        return count

        