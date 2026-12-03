class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        stack = []
        for asteroid in asteroids:
            if asteroid > 0:
                stack.append(asteroid)
            else:
                while stack:
                    top = stack.pop()
                    if top < 0:
                        stack.append(top)
                        stack.append(asteroid)
                        break
                    if top == abs(asteroid):
                        asteroid = 0
                        break
                    elif top > abs(asteroid):
                        stack.append(top)
                        break
                if not stack and abs(asteroid) > 0:
                    stack.append(asteroid)
            # print(stack)

        return stack