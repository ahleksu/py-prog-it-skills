import sys

def solve(stdin_data: str) -> str:
    lines = stdin_data.strip().split('\n')
    s1 = lines[0].lower()
    s2 = lines[1].lower()
    return "YES" if sorted(s1) == sorted(s2) else "NO"

if __name__ == "__main__":
    data = sys.stdin.read()
    print(solve(data))
