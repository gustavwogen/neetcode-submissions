class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        stack = []
        for asteroid in asteroids:
            while stack and stack[-1] > 0 and asteroid < 0:
                top = stack[-1]
                if top > abs(asteroid):
                    break
                elif top == abs(asteroid):
                    stack.pop()
                    break
                else:
                    stack.pop()
            else:
                stack.append(asteroid)
            # print(stack)
        return stack