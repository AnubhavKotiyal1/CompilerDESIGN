
import re

code = input("Enter source code: ")

tokens = re.findall(
    r'[A-Za-z_]\w*|\d+|==|<=|>=|!=|[+\-*/=<>]',
    code
)

keywords = ['int', 'float', 'char', 'if',
            'else', 'while', 'for', 'return']

operators = ['+', '-', '*', '/', '=', '==',
             '<', '>', '<=', '>=', '!=']

for token in tokens:
    if token in keywords:
        print(token, "-> Keyword")
    elif token.isdigit():
        print(token, "-> Number")
    elif token in operators:
        print(token, "-> Operator")
    else:
        print(token, "-> Identifier")