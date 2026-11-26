
table = {
    ('E', 'i'): 'TQ',
    ('Q', '+'): '+TQ',
    ('Q', '$'): '',
    ('T', 'i'): 'i'
}

s = input("Enter string: ") + '$'
stack = ['$', 'E']
i = 0

while stack:
    top = stack.pop()
    current = s[i]

    if top == current:
        i += 1
    elif top in ['E', 'Q', 'T']:
        rule = table.get((top, current))
        if rule is None:
            print("String Rejected")
            break
        stack.extend(reversed(rule))
    else:
        print("String Rejected")
        break
else:
    print("String Accepted" if i == len(s)
          else "String Rejected")
