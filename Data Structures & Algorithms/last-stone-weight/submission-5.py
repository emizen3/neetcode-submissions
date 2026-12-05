class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        stones.sort()
        while len(stones) > 1:
            if stones[-1] == stones[-2]:
                stones = stones[:-2]
            elif stones[-1] > stones[-2]:
                stones[-2] = (stones[-1] - stones[-2])
                stones = stones[:-1]
                stones.sort()
        if len(stones) == 1:
            return stones[0]
        return 0