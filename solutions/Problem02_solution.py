import sys

def solve(stdin_data: str) -> str:
    s = stdin_data.strip()
    return s[::-1]

if __name__ == "__main__":
    data = sys.stdin.read()
    print(solve(data))
