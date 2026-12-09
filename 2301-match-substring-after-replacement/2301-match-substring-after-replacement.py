class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        mp={}

        for a,b in mappings:
            if a not in mp:
                mp[a]=set()

            mp[a].add(b)


        n=len(s)
        m=len(sub)

        for i in range(n-m+1):
            match= True

            for j in range(m):
                if s[i+j]==sub[j]:
                    continue 
                

                if sub[j] in mp and s[i+j] in mp[sub[j]]:
                    continue 

                match = False
                break 


            if match:
                return True
        

        return False 