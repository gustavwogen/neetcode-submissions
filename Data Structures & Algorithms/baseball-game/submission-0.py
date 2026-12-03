class Solution:
    def calPoints(self, operations: List[str]) -> int:
        record = []
        record_sum = 0

        for op in operations:
            if op == "+":
                rec = int(record[-1]) + int(record[-2])
                record.append(rec)
                record_sum += rec
            elif op == "D":
                rec = int(record[-1]) * 2
                record.append(rec)
                record_sum += rec
            elif op == "C":
                rec = record.pop()
                record_sum -= rec
            else:
                record.append(int(op))
                record_sum += int(op)
        
        return record_sum