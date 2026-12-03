def greatest_of_three(a, b, c):
    if a >= b and a >= c:
        print("Greatest:", a)
    elif b >= a and b >= c:
        print("Greatest:", b)
    else:
        print("Greatest:", c)

greatest_of_three(12, 27, 19)