class Solution:
    def numRescueBoats(self, people: List[int], limit: int) -> int:
        people = sorted(people)
        l, r = 0, len(people) - 1
        ans = 0
        while l <= r:
            remain = limit - people[r]
            r -= 1
            if l <= r and remain >= people[l]:
                l += 1
            ans += 1
        return ans