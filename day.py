def compareTriplets(a, b):
    A = 0
    B = 0
    for i in range(0, 2, 1):
        if a[i] > b[i]:
            A = A + 1
        elif a[i] < b[i]:

            B = B + 1
            print(B)
    return A, B




    a = list(map(int, input().rstrip().split()))

    b = list(map(int, input().rstrip().split()))

    result = compareTriplets(a, b)

    fptr.write(' '.join(map(str, result)))
    fptr.write('\n')

    fptr.close()
