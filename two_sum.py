class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:## nums = [1,4,2,5], tar = 9-> [1,3]
        seen = {}
        for i, op1 in enumerate(nums):
            op2 = target - op1
            if op2 in seen.keys():
                return [seen[op2],i]
            else:
                seen[op1] = i

s=Solution()
print(s.twoSum([1,4,2,5], 9))
print(s.twoSum([1,4,0,5], 9))
print(s.twoSum([1,-4,2,5], 2))
print(s.twoSum([1,-4,1,5], 2))