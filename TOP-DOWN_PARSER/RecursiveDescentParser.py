
class Parser:
    def __init__(self, s):
        self.s = s.replace(" ", "")
        self.i = 0

    def E(self):
        self.T()
        while self.i < len(self.s) and self.s[self.i] == '+':
            self.i += 1
            self.T()

    def T(self):
        self.F()
        while self.i < len(self.s) and self.s[self.i] == '*':
            self.i += 1
            self.F()

    def F(self):
        if self.i < len(self.s) and self.s[self.i] == 'i':
            self.i += 1
        elif self.i < len(self.s) and self.s[self.i] == '(':
            self.i += 1
            self.E()
            if self.i >= len(self.s) or self.s[self.i] != ')':
                raise ValueError()
            self.i += 1
        else:
            raise ValueError()

s = input("Enter expression (use i as identifier): ")

try:
    p = Parser(s)
    p.E()
    print("String Accepted" if p.i == len(s.replace(" ", ""))
          else "String Rejected")
except ValueError:
    print("String Rejected")
