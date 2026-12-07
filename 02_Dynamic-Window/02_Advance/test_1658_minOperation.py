import pytest
from collections import defaultdict

# 逆向使用不定长滑窗解决，中间那一段一定是连续的，改为满足len(nums) - x 的情况下， 求中间最长连续区间的长度
class Solution:
    def minOperations(self, nums: list[int], x: int) -> int:
        left = 0
        ret = -1
        total = sum(nums)
        winSum = 0
        if (total - x < 0):
            return -1
        for i, c in enumerate(nums):
            winSum += c
            while (winSum > total - x):
                winSum -= nums[left]
                left += 1
            if (winSum == total - x):    
                ret = max(ret, i - left + 1)    
        return -1 if ret < 0 else len(nums) - ret
    
@pytest.mark.parametrize("args, expected", [
    ( ([1,1], 3), -1 ),
    ( ([1,1,4,2,3], 5), 2 ),
    ( ([5,6,7,8,9], 4), -1 ),
    ( ([3,2,20,1,1,3], 10), 5 ),
])
def test_solution(args, expected):
    assert Solution().minOperations(*args) == expected