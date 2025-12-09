a = int(input(':'))
b = int(input(':'))


def plus_num(a, b):

    if a > b:
        a, b = b, a

    sum_of_range = 0

    for i in range(a, b + 1):

        sum_of_range += i

    return sum_of_range


print(plus_num(a, b))


