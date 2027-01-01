class Solution:
    def numTeams(self, rating: list[int]) -> int:
        result = 0

        for j in range(1, len(rating) - 1):
            left_small = 0
            left_big = 0
            right_small = 0
            right_big = 0

            for i in range(j):
                if rating[i] < rating[j]:
                    left_small += 1
                else:
                    left_big += 1

            for k in range(j + 1, len(rating)):
                if rating[j] < rating[k]:
                    right_big += 1
                else:
                    right_small += 1
            
            result += (left_small * right_big + left_big * right_small)
        
        return result
