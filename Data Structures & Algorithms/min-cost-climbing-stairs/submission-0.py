class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        N=len(cost)
        
        if N < 2:
            return 0

        costs = [0]*N

        for i in range(2,N):
            
            costs[i] = min(
                costs[i-1] + cost[i-1],
                costs[i-2] + cost[i-2]
                )

        return min(costs[-1]+cost[-1],costs[-2]+cost[-2])
            
            