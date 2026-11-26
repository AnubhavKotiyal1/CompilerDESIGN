
def precedence(op):
    return 2 if op in ['*', '/'] else 1

def parse(s):
    values = []
    operators = []
    expect_operand = True

    for ch in s.replace(" ", ""):
        if ch.isalnum():
            if not expect_operand:
                return False
            values.append(ch)
            expect_operand = False

        elif ch in '+-*/':
            if expect_operand:
                return False

            while operators and precedence(operators[-1]) >= precedence(ch):
                operators.pop()
                if len(values) < 2:
                    return False
                values.pop()
                values.pop()
                values.append('E')

            operators.append(ch)
            expect_operand = True
        else:
            return False

    if expect_operand:
        return False

    while operators:
        operators.pop()
        if len(values) < 2:
            return False
        values.pop()
        values.pop()
        values.append('E')

    return len(values) == 1

s = input("Enter expression: ")

if parse(s):
    print("String Accepted")
else:
    print("String Rejected")
