import re

TOKEN_SPECIFICATION = [
    ("NUMBER",   r'\d+(\.\d*)?'),  # Integer or decimal number
    ("PLUS",     r'\+'),           # Addition
    ("MINUS",    r'-'),            # Subtraction
    ("TIMES",    r'\*'),           # Multiplication
    ("DIVIDE",   r'/'),            # Division
    ("LPAREN",   r'\('),           # Left parenthesis
    ("RPAREN",   r'\)'),           # Right parenthesis
    ("SKIP",     r'[ \t]+'),       # Skip spaces and tabs
    ("MISMATCH", r'.'),            # Any other character
]

tok_regex = '|'.join(f'(?P<{name}>{pattern})' for name, pattern in TOKEN_SPECIFICATION)
get_token = re.compile(tok_regex).match

class process_equation:
    def __init__(self, equation):
        self.equation:str = equation
    
    def add(self, a,b):
        return a + b

    def subtract(self, a,b):
        return a - b

    def multi(self, a,b):
        return a*b

    def div(self,a,b):
        if b == 0:
            return 0
        return a/b
    
    def lexer(self):
        pos = 0 
        tokens = []
        while pos < len(self.equation):
            match = get_token(self.equation,pos)
            if not match:
                raise SyntaxError(f'Unexpercted charecter at {pos} in {self.equation} shown as {self.equation[pos]}')
            kind = match.lastgroup
            value = match.group()
            if kind == "NUMBER":
                value = float(value) if "." in value else int(value)
                tokens.append((kind, value))
            elif kind in {"PLUS", "MINUS", "TIMES", "DIVIDE", "LPAREN", "RPAREN"}:
                tokens.append((kind, value))
            elif kind == "SKIP":
                pass
            elif kind == "MISMATCH":
                raise SyntaxError(f"Unexpected Charecter {value}")
            pos = match.end()
        return tokens
    
    def calculate(self):
        tokens = self.lexer()
        output = []
        stack = []
        for kind, value in tokens:
            if kind == 'NUMBER':
                
                 

            

            
equation = process_equation("3 + 4 * (2 * 3)")
print(equation.lexer())

    
