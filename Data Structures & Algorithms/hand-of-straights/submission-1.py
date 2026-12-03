class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        if len(hand) % groupSize != 0:
            return False
        num_groups = len(hand) // groupSize
        print(f"{num_groups = }")
        c = Counter(hand)
        print(c)
        hand.sort()
        print(hand)
        for card in hand:
            if c[card] > 0:
                for i in range(card, card + groupSize):
                    if not c[i]:
                        return False
                    c[i] -= 1
        return True