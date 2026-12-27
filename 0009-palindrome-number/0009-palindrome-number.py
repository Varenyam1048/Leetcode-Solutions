class Solution:
    def isPalindrome(self, x: int) -> bool:
        OG=x
        rev=0
        if x<0:
            return False

        while x>0:
            digit=x%10
            rev=rev*10+digit
            x=x//10
        
        return rev==OG