import sys

def solve(stdin_data: str) -> str:
    s = stdin_data.strip()
    vowels = set('aeiouAEIOU')
    count = sum(1 for char in s if char in vowels)
    return str(count)

if __name__ == "__main__":
    data = sys.stdin.read()
    print(solve(data))
