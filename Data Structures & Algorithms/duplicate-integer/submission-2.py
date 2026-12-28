class Solution:
  #def hasDuplicate(self, nums: List[int]) -> bool:
     def hasDuplicate(self,nums):
       return len(nums)!= len(set(nums))  
nums=[1,2,3,3]                
obj=Solution() 
print(obj.hasDuplicate(nums))                   
