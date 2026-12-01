class Solution:
    def longest_consecutive_sequence(self,nums):
        numset=set(nums)
        longest=0
        for n in nums:
            if (n-1) not in numset:
                length=0
                while(n+length) in numset:
                    length+=1
                    
                longest=max(length,longest)
        return longest 