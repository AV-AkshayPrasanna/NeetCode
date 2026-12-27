class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        x, y, z = target
        a = b = c = False

        for i, j, k in triplets:
            if i <= x and j <= y and k <= z:
                a |= i == x
                b |= j == y
                c |= k == z

        return a and b and c