import sys

def solve(stdin_data: str) -> str:
    n = int(stdin_data.strip())
    result = 1
    for i in range(2, n + 1):
        result *= i
    return str(result)

if __name__ == "__main__":
    data = sys.stdin.read()
    print(solve(data))
