class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        l = 0
        r = 0

        LongestS = 0

        while r < len(s):
            
            currStr = "".join(s[l:r+1])
            if len(currStr) != len(set(currStr)):
                l = l+1

            LongestS = max(LongestS, r-l+1)
            r+=1
        return LongestS
        