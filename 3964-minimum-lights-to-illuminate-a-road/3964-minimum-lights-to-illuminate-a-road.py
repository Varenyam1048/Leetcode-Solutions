class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        start = [-1] * n

        
        for i in range(n):
            if lights[i] > 0:
                left = max(0, i - lights[i])
                right = min(n - 1, i + lights[i])

                start[left] = max(start[left], right)

        count = 0
        covered = -1

        for i in range(n):

            
            covered = max(covered, start[i])

            
            if i > covered:
                count += 1

               
                j = min(i + 1, n - 1)

              
                covered = max(covered, j + 1)

        return count