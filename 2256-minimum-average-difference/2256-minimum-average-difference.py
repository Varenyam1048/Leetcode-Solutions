class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n=len(nums)
        T_sum=sum(nums)
        L_sum=0

        min_diff=float('inf')
        ans=0


        for i in range(n):
            L_sum+=nums[i]
            R_sum=T_sum - L_sum

            L_avg=L_sum//(i+1)

            if i==n-1:
                R_avg=0
            else:
                R_avg=R_sum//(n-i-1)

            diff=abs(L_avg-R_avg)

            if diff<min_diff:
                min_diff=diff
                ans=i
        
        return ans 
