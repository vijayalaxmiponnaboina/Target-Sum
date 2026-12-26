class Solution:
    def rec(self,i,sum,nums,target,dp,offset):

        # base case
        if i==len(nums):
            if sum==target:
                return 1
            return 0
        if dp[i][sum+offset]!=-1:
            return dp[i][sum+offset]
        # take case
        take=self.rec(i+1,sum+nums[i],nums,target,dp,offset) 

        # not take case
        not_take=self.rec(i+1,sum-nums[i],nums,target,dp,offset)

        dp[i][sum+offset]=take + not_take

        # result
        return dp[i][sum+offset]

    def findTargetSumWays(self, nums: list[int], target: int) -> int:
        n=len(nums)
        total=sum(nums)
        offset=total
        dp=[[-1 for j in range(2*total+1)] for i in range(n+1)]
        return self.rec(0,0,nums,target,dp,offset)