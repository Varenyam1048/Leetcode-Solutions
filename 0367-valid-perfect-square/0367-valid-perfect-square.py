class Solution:
    def isPerfectSquare(self, num: int) -> bool:
        if num<0:
            return False
        if num==0:
            return True 

        def RT(n):
            y=1
            while y*y<=n:
                if y*y==n:
                    return True
                y+=1
            return False 
        return RT(num)

