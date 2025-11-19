import sys

def solve(stdin_data: str) -> str:
    lines = stdin_data.strip().split('\n')
    s = lines[0]
    n = int(lines[1])
    word_set = set(lines[2:2+n])
    length = len(s)
    dp = [False] * (length + 1)
    dp[0] = True
    for i in range(1, length + 1):
        for j in range(i):
            if dp[j] and s[j:i] in word_set:
                dp[i] = True
                break
    return "YES" if dp[length] else "NO"

if __name__ == "__main__":
    data = sys.stdin.read()
    print(solve(data))
