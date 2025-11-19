import sys

def solve(stdin_data: str) -> str:
    s = stdin_data.strip().lower()
    return "YES" if s == s[::-1] else "NO"

if __name__ == "__main__":
    data = sys.stdin.read()
    print(solve(data))
