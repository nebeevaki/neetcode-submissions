class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        count = [0] * 26
        right = 0
        res = 0
        for left in range(len(s)):
            while right < len(s) and sum(count) - max(count) <= k:
                count[ord(s[right]) - ord("A")] += 1
                if sum(count) - max(count) <= k: res = max(res, sum(count))
                right += 1
            count[ord(s[left]) - ord("A")] -= 1
        return res
