class Solution:
    def canMakeArithmeticProgression(self, arr: list[int]) -> bool:
        arr=sorted(arr)
        n=len(arr)
        d= arr[1]-arr[0]


        for i in range(n-1):
            if arr[i+1]-arr[i]!=d:
                return False
        
        return True 