
s = input("Enter expression: ") + "$"
stack = ""

while s[0] != '$':
    stack += s[0]
    s = s[1:]
    print("Shift:", stack)

    while True:
        if stack.endswith("i"):
            stack = stack[:-1] + "E"
            print("Reduce E->i")
        elif stack.endswith("E+E"):
            stack = stack[:-3] + "E"
            print("Reduce E->E+E")
        elif stack.endswith("E*E"):
            stack = stack[:-3] + "E"
            print("Reduce E->E*E")
        else:
            break

if stack == "E":
    print("String Accepted")
else:
    print("String Rejected")
