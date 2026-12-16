class Solution:
    def rob(self, nums: List[int]) -> int:
        N=len(nums)

        

        if N < 2:
            return nums[0]
        if N == 2:
            return nums[0] if nums[0] >= nums[1] else nums[1]

        rewards=[0] * N
        rewards[0], rewards[1] = nums[0], max(nums[0],nums[1])

        for i in range(2,N):

            rewards[i] = max(
                nums[i]+rewards[i-2],
                rewards[i-1]
            )
        

        return max(
            rewards[-2], 
            rewards[-1])

