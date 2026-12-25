def fat(x):
    if x < 0:
        raise ValueError("O fatorial não é definido para números negativos.")
    if x == 0 or x == 1:
        return 1
    else:
        return x * fat(x - 1)
