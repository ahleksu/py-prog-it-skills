import sys

def solve(stdin_data: str) -> str:
    lines = stdin_data.strip().split('\n')
    n = int(lines[0])
    arr = list(map(int, lines[1].split()))
    dp = [1] * n
    for i in range(1, n):
        for j in range(i):
            if arr[j] < arr[i]:
                dp[i] = max(dp[i], dp[j] + 1)
    return str(max(dp))

if __name__ == "__main__":
    data = sys.stdin.read()
    print(solve(data))
