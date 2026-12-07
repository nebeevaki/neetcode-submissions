class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        count_1 = [0] * 26
        for char in s1:
            count_1[ord(char) - ord("a")] += 1
        
        count_2 = [0] * 26
        right = 0
        for left in range(len(s2)):
            while right < len(s2) and count_2[ord(s2[right]) - ord("a")] < count_1[ord(s2[right]) - ord("a")]:
                count_2[ord(s2[right]) - ord("a")] += 1
                if count_1 == count_2:
                    return True
                right += 1
            if left == right:
                right += 1
            else:
                count_2[ord(s2[left]) - ord("a")] -= 1
        
        return False

        