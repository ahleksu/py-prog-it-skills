import sys

def solve(stdin_data: str) -> str:
    a, b = map(int, stdin_data.strip().split())
    return str(a + b)

if __name__ == "__main__":
    data = sys.stdin.read()
    print(solve(data))
