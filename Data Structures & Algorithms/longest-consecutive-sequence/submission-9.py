class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        numset = set(nums)
        
        max_len = 0
        curr_len = 0

        for num in numset:
            if num-1 not in numset:
                curr_len = 1
                while (num + curr_len) in numset:
                    curr_len +=1
                max_len = max(curr_len, max_len)

        return max_len
