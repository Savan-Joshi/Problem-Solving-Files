t = int(input())

for _ in range(t):
    s = input().strip()

    if len(s) > 1 and s[0] != s[-1]:
        s = s[:-1] + s[0]

    print(s)