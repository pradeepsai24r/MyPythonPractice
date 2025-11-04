class Solution:
    def maxProd(self, nums: list[int]) -> int: ### [2,-1,3,4]
        n = len(nums)
        max_p = 1
        for i in range(n):
            prod = 1
            for j in range(i,n):
                prod *= nums[j]
                max_p = max(prod, max_p)
        return max_p

s=Solution()
print(s.maxProd([2,1,3,4])) # 24
print(s.maxProd([2,-1,3,4])) # 12
print(s.maxProd([2,-1,-3,4])) # 24
print(s.maxProd([-2,-1,-3,-4])) # 24
print(s.maxProd([-2,0,-1,-3,-4])) # 12
