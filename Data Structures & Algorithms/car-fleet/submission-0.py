class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        stack = []
        res = 0
        zipped_position_speed = zip(position, speed)
        lst = sorted(zipped_position_speed, reverse=True)
        for position, speed in lst:
            distance = target - position
            time = distance / speed
            if not stack:
                stack.append(time)
            else:
                if stack[-1] < time:
                    stack.append(time)  

        return len(stack)