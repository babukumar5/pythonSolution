a, b = map(int, input().split())

found = False

for i in range(a, b + 1):
    lucky = True

    for ch in str(i):
        if ch != '4' and ch != '7':
            lucky = False
            break

    if lucky:
        print(i, end=" ")
        found = True

if not found:
    print(-1)
