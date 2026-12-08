class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:
        left = 0
        right = k - 1

        for i in range(k, len(arr)):
            if abs(arr[i] - x) < abs(arr[left] - x) or arr[i] == arr[left]:
                left += 1
                right += 1
        return arr[left:right + 1]