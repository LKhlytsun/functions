def alanyze(goal, *args:float):
    suma = sum(args)
    good = 0
    for i in args:
        if i > args[0]:
            good += 1
    return [suma, good]

print(alanyze(50000, 45000, 52000, 60000, 30000))

