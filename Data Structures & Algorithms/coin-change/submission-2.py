class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        changes = {}
        def changer(amount):
            print(f"{amount = }")
            if not amount:
                return 0
            if amount in changes:
                return changes[amount]
            
            min_changes = float("inf")
            for coin in coins:
                if amount - coin >= 0:
                    min_changes = min(min_changes, 1 + changer(amount-coin))
                    
            changes[amount] = min_changes
            return min_changes
                    
        
        min_changes = changer(amount)
        return min_changes if min_changes < float("inf") else -1