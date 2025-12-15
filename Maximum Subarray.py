class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        maxSum=0
        leftsum=0
        for i in range(len(nums)):
            leftsum+=nums[i]
            leftsum=max(0,leftsum)
            maxSum=max(maxSum,leftsum)

        return maxSum