class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:

        cars = sorted(zip(position, speed), reverse=True)
        group_time = (target - cars[0][0]) / cars[0][1]
        ans = 1

        for i in range(1, len(cars)):
            pos, speed = cars[i]
            now_time = (target - pos) / speed
            if now_time > group_time:
                group_time = now_time
                ans += 1 
        
        return ans 