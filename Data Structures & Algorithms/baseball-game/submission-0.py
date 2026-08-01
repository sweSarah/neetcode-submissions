class Solution:
    def calPoints(self, operations: List[str]) -> int:
        total = []
        for op in operations:
            match op:
                case '+': total.append(total[-1] + total[-2])
                case 'D': total.append(2 * total[-1])
                case 'C': total.pop()
                case _ : total.append(int(op))
        return sum(total)