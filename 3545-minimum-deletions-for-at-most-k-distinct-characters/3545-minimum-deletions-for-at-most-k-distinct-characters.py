

class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq=Counter(s)
        freq=sorted(freq.values())

        x=len(freq)-k

        if x<=0:
            return 0

        ans = sum(freq[:x])
        return ans