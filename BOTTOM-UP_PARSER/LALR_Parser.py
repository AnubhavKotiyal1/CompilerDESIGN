
def lalr_parser(s):
    stack = []

    for ch in s:
        if ch not in ['a', 'b']:
            return False

        stack.append(ch)
        print("Shift:", stack)

    if stack == ['a', 'b']:
        stack.pop()
        stack.pop()
        stack.append('A')
        print("Reduce A -> b")

        stack = ['S']
        print("Reduce S -> aA")
        return True

    return False

s = input("Enter string: ")

if lalr_parser(s):
    print("String Accepted")
else:
    print("String Rejected")