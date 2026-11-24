import math


def printTable(n):
    f = math.factorial(n)
    print(" " * (math.floor(math.log10(f))) + "i : " + " ".join(str(j) for j in range(n)))
    for i in range(f):
        s = ""
        for j in range(n):
            s += str(((i - j) % n + (i + j) // n) % n) + " "
        if i != 0: print(" " * (math.floor(math.log10(f)) - math.floor(math.log10(i))) + str(i), ":", s)
        else: print(" " * (math.floor(math.log10(f))) + str(i), ":", s)

printTable(5)