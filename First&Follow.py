
n = int(input("Enter number of productions: "))
grammar = {}

for _ in range(n):
    lhs, rhs = input("Enter production: ").replace(" ", "").split("=")
    grammar[lhs] = rhs.split("|")

first = {x: set() for x in grammar}
follow = {x: set() for x in grammar}

def find_first(x):
    if x not in grammar:
        return {x}

    result = set()

    for rule in grammar[x]:
        if rule == '#':
            result.add('#')
            continue

        for symbol in rule:
            f = find_first(symbol)
            result.update(f - {'#'})

            if '#' not in f:
                break
        else:
            result.add('#')

    return result

for nt in grammar:
    first[nt] = find_first(nt)

start = next(iter(grammar))
follow[start].add('$')

changed = True
while changed:
    changed = False

    for lhs, rules in grammar.items():
        for rule in rules:
            for i, symbol in enumerate(rule):
                if symbol not in grammar:
                    continue

                old = len(follow[symbol])

                if i + 1 < len(rule):
                    f = find_first(rule[i + 1])
                    follow[symbol].update(f - {'#'})
                    if '#' in f:
                        follow[symbol].update(follow[lhs])
                else:
                    follow[symbol].update(follow[lhs])

                if len(follow[symbol]) != old:
                    changed = True

print("\nFIRST:")
for nt in grammar:
    print(nt, "=", first[nt])

print("\nFOLLOW:")
for nt in grammar:
    print(nt, "=", follow[nt])


'''
Enter number of productions: 2
Enter production: S=AB
Enter production: A=a|#
'''
