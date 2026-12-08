class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:

        prev = 0
        cars = sorted(zip(position, speed), reverse=True)

        stack = []
        

        for p,s in cars:
            time = (target - p) / s

            if time > prev:
                stack.append(p)
                prev = time

        return len(stack)