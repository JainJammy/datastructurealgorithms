#[1,1,2,2,3]#
class Solution:
    def top_k_frequent_elements(self,nums,k):
        count={}
        freq=[[] for  i in range(len(nums)+1)]
        for n in nums:
            count[n]=1+count.get(n,0)
        for c,n in count.items():
            freq[n].append(c)
        
        res=[]

        for i in range(len(nums),-1,0,-1):
            for n in freq[i]:
                res.append(n)
                if len(res)==k:
                    return res
                
if __name__ == "__main__":
    obj=Solution()
    print(obj.top_k_frequent_elements([1,1,2,3,3],k=2))