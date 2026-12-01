class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:

        def gcd(x,y):
            while y:
                x,y=y,x%y
            return x

        def lcm(x,y):
            return (x*y)//gcd(x,y)

        ab=lcm(a,b)
        ac=lcm(a,c)
        bc=lcm(b,c)
        abc=lcm(ab,c)

        def count(mid):
            return(mid//a+mid//b+mid//c-mid//ab-mid//bc-mid//ac+mid//abc)

        l=1
        h=2*10**9

        while l<h:
            mid=(l+h)//2

            if count(mid)>=n:
                h=mid
            else:
                l=mid+1
        

        return l
        