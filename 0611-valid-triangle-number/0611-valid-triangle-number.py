class Solution:
    def triangleNumber(self, nums: list[int]) -> int:
        nums.sort()
        n=len(nums)
        count=0

        for k in range(n-1,1,-1):
            l=0
            r=k-1

            while l<r:
                if nums[l]+nums[r]>nums[k]:
                    count+=r-l
                    r-=1
                else:
                    l+=1
        return count 