import sys

def solve(stdin_data: str) -> str:
    n = int(stdin_data.strip())
    if n == 0:
        return "0"
    if n == 1:
        return "1"
    prev, curr = 0, 1
    for _ in range(2, n + 1):
        prev, curr = curr, prev + curr
    return str(curr)

if __name__ == "__main__":
    data = sys.stdin.read()
    print(solve(data))
