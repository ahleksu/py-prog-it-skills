import sys

def solve(stdin_data: str) -> str:
    binary_str = stdin_data.strip()
    return str(int(binary_str, 2))

if __name__ == "__main__":
    data = sys.stdin.read()
    print(solve(data))
