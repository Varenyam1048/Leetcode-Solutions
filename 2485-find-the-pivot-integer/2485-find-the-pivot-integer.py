class Solution:
    def pivotInteger(self, n: int) -> int:
        sum=n*(n+1)//2

        for x in range(1,n+1):
            left_sum=x*(x+1)//2

            if left_sum==(sum-left_sum+x):
                return x 
        
        return -1