class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        if len(hand) % groupSize != 0:
            return False
        c = Counter(hand)
        # print(c)
        hand.sort()
        # print(hand)
        for card in hand:
            if c[card] > 0:
                for i in range(groupSize):
                    if c[card]:
                        c[card] -= 1
                        card += 1
                    else:
                        return False
        return True