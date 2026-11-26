
def clr_parser(s):
    stack = []
    i = 0

    # Shift a
    if i < len(s) and s[i] == 'a':
        stack.append('a')
        i += 1
        print("Shift a")
    else:
        return False

    # Shift b
    if i < len(s) and s[i] == 'b':
        stack.append('b')
        i += 1
        print("Shift b")
    else:
        return False

    # Reduce A -> b
    stack.pop()
    stack.append('A')
    print("Reduce A -> b")

    # Reduce S -> aA
    if stack == ['a', 'A'] and i == len(s):
        stack = ['S']
        print("Reduce S -> aA")
        return True

    return False

s = input("Enter string: ")

if clr_parser(s):
    print("String Accepted")
else:
    print("String Rejected")