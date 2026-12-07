class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        h=len(hamsters)
        for i in range (h-2):
            if hamsters[i]==hamsters[i+1]==hamsters[i+2]=='H':
                return -1
        hamsters = list(hamsters)
        count=0

        for i in range (h):
            if hamsters[i]=='H':
                if i > 0 and hamsters[i-1] == 'F':
                    continue
                if  i+1<h and hamsters[i+1]=='.':
                    hamsters[i+1]='F'
                    count+=1
                elif i-1>=0 and hamsters[i-1]=='.':
                    hamsters[i-1]='F'
                    count+=1
                else:
                    return -1
        
        return count 