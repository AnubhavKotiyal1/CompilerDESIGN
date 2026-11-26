
def lr_parser(s):
    stack = []

    for ch in s:
        stack.append(ch)
        print("Shift:", stack)

        if stack[-1] == 'b':
            stack.pop()
            stack.append('A')
            print("Reduce A->b")

        if len(stack) >= 2 and stack[-2:] == ['a', 'A']:
            stack = ['S']
            print("Reduce S->aA")

    if stack == ['S']:
        print("String Accepted")
    else:
        print("String Rejected")

s = input("Enter string: ")
lr_parser(s)
