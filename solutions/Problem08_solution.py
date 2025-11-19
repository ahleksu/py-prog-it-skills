import sys

def solve(stdin_data: str) -> str:
    n = int(stdin_data.strip())
    if n == 2:
        return "PRIME"
    if n % 2 == 0:
        return "COMPOSITE"
    limit = int(n**0.5)
    for i in range(3, limit + 1, 2):
        if n % i == 0:
            return "COMPOSITE"
    return "PRIME"

if __name__ == "__main__":
    data = sys.stdin.read()
    print(solve(data))
