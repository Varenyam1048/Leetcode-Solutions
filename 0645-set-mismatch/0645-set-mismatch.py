class Solution:
    def findErrorNums(self, nums: list[int]) -> list[int]:
        seen=set()
        duplicates=0

        for i in nums:
            if i in seen:
                duplicate=i
            else:
                seen.add(i)

        missing=0
        n=len(nums)

        for i in range(1,n+1):
            if i not in seen:
                missing=i

        return [duplicate,missing]

        