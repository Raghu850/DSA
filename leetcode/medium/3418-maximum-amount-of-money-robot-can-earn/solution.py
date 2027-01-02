class Solution:
    def maximumAmount(self, coins: List[List[int]]) -> int:
        n = len(coins[0])
        N = -10**12
        A = [N] * n; B = [N] * n; C = [N] * n
        A[0] = B[0] = C[0] = 0
        for row in coins:
            a = b = c = N
            for j, x in enumerate(row):
                if A[j] > a: a = A[j]
                if B[j] > b: b = B[j]
                if C[j] > c: c = C[j]
                if x >= 0:
                    a += x; b += x; c += x
                else:
                    c = c + x if c + x > b else b
                    b = b + x if b + x > a else a
                    a += x
                A[j] = a; B[j] = b; C[j] = c
        return C[-1]