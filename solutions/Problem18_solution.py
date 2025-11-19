import sys

def solve(stdin_data: str) -> str:
    lines = stdin_data.strip().split('\n')
    n = int(lines[0])
    cost = []
    for i in range(1, n + 1):
        cost.append(list(map(int, lines[i].split())))
    INF = float('inf')
    dp = [[INF] * n for _ in range(1 << n)]
    dp[1][0] = 0
    for mask in range(1 << n):
        for i in range(n):
            if dp[mask][i] == INF:
                continue
            if not (mask & (1 << i)):
                continue
            for j in range(n):
                if mask & (1 << j):
                    continue
                new_mask = mask | (1 << j)
                dp[new_mask][j] = min(dp[new_mask][j], dp[mask][i] + cost[i][j])
    all_visited = (1 << n) - 1
    result = INF
    for i in range(n):
        result = min(result, dp[all_visited][i] + cost[i][0])
    return str(result)

if __name__ == "__main__":
    data = sys.stdin.read()
    print(solve(data))
