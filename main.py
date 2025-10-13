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
        self.current_token: Token | None = None

    def error(self):
        raise Exception("An error occured while parsing the code!")

    def skip_whitespace(self):
        self.pos += 1

    def get_next_token(self):
        text = self.text

        if self.pos > len(self.text) - 1:
            return Token(EOF, None)

        current_char: str = text[self.pos]

        while current_char.isspace():
            self.skip_whitespace()
            current_char = text[self.pos]

        while current_char.isdigit():
            token = Token(INTEGER, int(current_char))
            self.pos += 1
            return token

        if current_char == "-":
            token = Token(MINUS, current_char)
            self.pos += 1
            return token

        while current_char.isdigit():
            token = Token(INTEGER, int(current_char))
            self.pos += 1
            return token

        self.error()

    def eat(self, token_type):

        if not self.current_token:
            return

        if self.current_token.type == token_type:
            self.current_token = self.get_next_token()
        else:
            self.error()

    def expr(self):
        """expr -> INTEGERS + INTEGERS"""

        left = []
        right = []

        while 1:
            self.current_token = self.get_next_token()
            if not self.current_token.type == INTEGER:
                break

            left.append(self.current_token.value)

        op = self.current_token
        self.eat(MINUS)

        while 1:
            if not self.current_token.type == INTEGER:
                break

            right.append(self.current_token.value)
            self.current_token = self.get_next_token()

        result = int("".join([str(x) for x in left])) - int(
            "".join([str(x) for x in right])
        )

        return result


def main():
    while 1:
        try:
            text = input(">")

        except EOFError:
            break

        if not text:
            continue

        interpreter = Interpreter(text)
        print(interpreter.expr())


if __name__ == "__main__":
    main()
