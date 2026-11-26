#grammar -- S → ab | ac.
def parse(s):
    i = 0

    # First production: S -> ab
    if s[i:i+2] == "ab" and len(s) == 2:
        return True

    # Backtrack and try S -> ac
    i = 0
    if s[i:i+2] == "ac" and len(s) == 2:
        return True

    return False

s = input("Enter string: ")

if parse(s):
    print("String Accepted")
else:
    print("String Rejected")
 
def parse(s):
    i = 0

    # First production: S -> ab
    if s[i:i+2] == "ab" and len(s) == 2:
        return True

    # Backtrack and try S -> ac
    i = 0
    if s[i:i+2] == "ac" and len(s) == 2:
        return True

    return False

s = input("Enter string: ")

if parse(s):
    print("String Accepted")
else:
    print("String Rejected")

def parse(s):
    i = 0

    # First production: S -> ab
    if s[i:i+2] == "ab" and len(s) == 2:
        return True

    # Backtrack and try S -> ac
    i = 0
    if s[i:i+2] == "ac" and len(s) == 2:
        return True

    return False

s = input("Enter string: ")

if parse(s):
    print("String Accepted")
else:
    print("String Rejected")
