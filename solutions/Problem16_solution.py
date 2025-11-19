import sys

def solve(stdin_data: str) -> str:
    lines = stdin_data.strip().split('\n')
    n, amount = map(int, lines[0].split())
    coins = list(map(int, lines[1].split()))
    dp = [float('inf')] * (amount + 1)
    dp[0] = 0
    for i in range(1, amount + 1):
        for coin in coins:
            if coin <= i and dp[i - coin] != float('inf'):
                dp[i] = min(dp[i], dp[i - coin] + 1)
    return str(dp[amount]) if dp[amount] != float('inf') else "-1"

if __name__ == "__main__":
    data = sys.stdin.read()
    print(solve(data))
