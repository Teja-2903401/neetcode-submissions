class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count={}
        for ch in nums:
            count[ch]=count.get(ch,0)+1
        result= sorted(count,key=count.get,reverse=True)
        return result[:k]
nums=[1,1,1,2,2,3]
k=2        
obj= Solution()
print(obj.topKFrequent(nums,k))            