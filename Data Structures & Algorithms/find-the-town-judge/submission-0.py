class Solution:
    def findJudge(self, n: int, trust: List[List[int]]) -> int:
        trust_self = {}
        trust_others = set()
        
        for pair in trust:
            trust_others.add(pair[0])
            trust_self[pair[1]] = trust_self.get(pair[1], 0) + 1
        
        for i in range(1, n + 1):
            if i not in trust_others and trust_self.get(i, 0) == n - 1:
                return i
        
        return -1