INTEGER = "INTEGER"
PLUS = "PLUS"
EOF = "EOF"
MINUS = "MINUS"


class Token:
    def __init__(self, type, value) -> None:
        self.type = type
        self.value = value

    def __str__(self) -> str:
        return f"Token({self.type}, {repr(self.value)})"

    def __repr__(self) -> str:
        return self.__str__()


class Interpreter:
    def __init__(self, text) -> None:
        self.text = text
        self.pos = 0
        self.current_token = None
        self.current_char = self.text[self.pos]

    def error(self):
        raise Exception("An error occured while parsing the code!")

    def advance(self):
        self.pos += 1
        if self.pos > len(self.text) - 1:
            self.current_char = None
        else:
            self.current_char = self.text[self.pos]

    def skip_whitespace(self):
        while self.current_char is not None and self.current_char.isspace():
            self.advance()

    def get_integer(self):
        digits = ""
        while self.current_char is not None and self.current_char.isdigit():
            digits += self.current_char
            self.advance()

        return int(digits)

    def get_next_token(self):
        while self.current_char is not None:
            if self.current_char.isspace():
                self.skip_whitespace()
                continue

            if self.current_char.isdigit():
                return Token(INTEGER, self.get_integer())

            if self.current_char == "-":
                self.advance()
                return Token(MINUS, "-")

            if self.current_char == "+":
                self.advance()
                return Token(PLUS, "+")

            self.error()
        return Token(EOF, None)

    def eat(self, token_type):

        if not self.current_token:
            return

        if self.current_token.type == token_type:
            self.current_token = self.get_next_token()
        else:
            self.error()

    def expr(self):
        """expr -> INTEGERS (+/-) INTEGERS"""

        self.current_token = self.get_next_token()

        left = self.current_token
        self.eat(INTEGER)

        op = self.current_token

        if not op:
            self.error()

        if op.type == PLUS:
            self.eat(PLUS)
        elif op.type == MINUS:
            self.eat(MINUS)

        right = self.current_token
        self.eat(INTEGER)

        result = 0

        if op.type == PLUS:
            result = left.value + right.value
        elif op.type == MINUS:
            result = left.value - right.value

        return result


def main():
    while 1:
        try:
            text = input("calc> ")

        except EOFError:
            break

        if not text:
            continue

        interpreter = Interpreter(text)
        print(interpreter.expr())


if __name__ == "__main__":
    main()
