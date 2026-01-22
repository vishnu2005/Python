
def fibonacci(n, ls):
    if n == 0:
        return ls
    if len(ls) < 2:
        ls.append(1)
    else:
        ls.append(ls[-1] + ls[-2])
    return fibonacci(n-1, ls)

ls = []
ls = fibonacci(6, ls)
print(ls)
