class Solution:
    def findDisappearedNumbers(self, nums: list[int]) -> list[int]:
        s= set(nums)
        n=len(nums)
        result=[]
        for i in range(1,n+1):
            if i not in s :
                result.append(i)
        return result