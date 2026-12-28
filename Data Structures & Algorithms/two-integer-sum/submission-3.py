

class Solution:
    def twoSum(self, nums, target):
        seen = {}

        for i in range(len(nums)):
            complement = target - nums[i]

            if complement in seen:
                return [seen[complement], i]

            seen[nums[i]] = i

        return []


nums = [3, 2, 4]
target = 6

obj = Solution()
print(obj.twoSum(nums, target))
