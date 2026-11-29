class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        while len(stones) != 1:
            if len(stones) == 0:
                return 0
            stones.sort()
            diff = stones[-1] - stones[-2]
            if diff == 0:
                stones = stones[:-2]
            else:
                stones[-2] = diff
                stones = stones[:-1]
        return stones[0]