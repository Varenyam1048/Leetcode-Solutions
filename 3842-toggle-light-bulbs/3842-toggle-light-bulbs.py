class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        ans=[]

        n=len(bulbs)

        for i in range(n):
            if bulbs[i] in ans:
                ans.remove(bulbs[i])
            else:
                ans.append(bulbs[i])
            
        return sorted(ans)
            