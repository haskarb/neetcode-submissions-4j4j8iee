class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        diff = {}
        for i, item in enumerate(nums):
            diff[nums[i]] = i
        print(diff)
        for i, item in enumerate(nums):
            if target-item in diff.keys() and diff[target-item]!=i:
                print(item, diff[item])
                return [min(i, diff[target-item]), max(i, diff[target-item])]
