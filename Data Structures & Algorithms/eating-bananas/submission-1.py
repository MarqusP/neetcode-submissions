class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l, r = 1, max(piles)
        min_k = r

        while l <= r:
            # calculate the mid or k val
            k = (l + r) // 2

            # see how many hours is takes to eat all bananas with k
            hours = 0
            for i in piles:
                hours += math.ceil(i/k)

            if hours <= h:
                min_k = min(min_k, k)
                r = k - 1
            else:
                l = k + 1

        return min_k
            

            
            
            
                