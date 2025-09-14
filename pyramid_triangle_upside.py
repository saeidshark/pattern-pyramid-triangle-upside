x = 10

for i in range(x):
    for j in range(i):
        print(' ', end='')
    for k in range(2 * (x - i) - 1):
        print('*', end='')

    print()
