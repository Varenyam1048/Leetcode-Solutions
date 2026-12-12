class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        nums.sort(key=abs, reverse=True)
        n=len(nums)
        a = nums[0]
        b= nums[1]

        return abs(a*b*(10**5))