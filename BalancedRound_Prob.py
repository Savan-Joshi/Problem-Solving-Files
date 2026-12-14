t = int(input())

for _ in range(t):
    n, k = map(int, input().split())
    a = list(map(int, input().split()))

    a.sort()

    cnt = 1
    mx = 1

    for i in range(1, n):
        if a[i] - a[i - 1] <= k:
            cnt += 1
        else:
            cnt = 1

        if cnt > mx:
            mx = cnt

    print(n - mx)