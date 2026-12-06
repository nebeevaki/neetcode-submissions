class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        chars = set()
        ans = right = 0
        for left in range(len(s)):
            while right < len(s) and s[right] not in chars:
                chars.add(s[right])
                ans = max(ans, right - left + 1)
                right += 1
            chars.remove(s[left])
        return ans

