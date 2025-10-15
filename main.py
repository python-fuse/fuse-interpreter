INTEGER = "INTEGER"
PLUS = "PLUS"
EOF = "EOF"
MINUS = "MINUS"


class Token:
    """A respresentation of a TOKEN"""

    def __init__(self, type, value) -> None:
        # token type
        self.type = type
        # token value
        self.value = value

    def __str__(self) -> str:
        """String representation of a class instance"""
        return f"Token({self.type}, {repr(self.value)})"

    def __repr__(self) -> str:
        return self.__str__()


class Interpreter:
    def __init__(self, text) -> None:
        # Input code
        self.text = text
        # Position to start lexing from
        self.pos = 0
        # Currently lexed token
        self.current_token = None
        # currently parsed caharacter from the input string
        self.current_char = self.text[self.pos]

    def error(self):
        raise Exception("An error occured while parsing the code!")

    def advance(self):
        """Move to next character or set current character no None if at end of file"""
        self.pos += 1
        if self.pos > len(self.text) - 1:
            self.current_char = None
        else:
            self.current_char = self.text[self.pos]

    def skip_whitespace(self):
        """Ignore whitespace"""
        while self.current_char is not None and self.current_char.isspace():
            self.advance()

    def get_integer(self):
        """Method to get a set of contiguous digits"""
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

    ##############################################
    #   Parser/Interpreter                      #
    #############################################
    def eat(self, token_type):
        """Consume current token if it matches the proposed token type or raise an error"""
        if not self.current_token:
            return

        if self.current_token.type == token_type:
            self.current_token = self.get_next_token()
        else:
            self.error()

    def term(self):
        token = self.current_token
        if token:
            self.eat(INTEGER)
            return token.value
        self.error()

    def expr(self):
        """expr -> INTEGERS (+/-) INTEGERS"""

        self.current_token = self.get_next_token()

        result = self.term()
        while self.current_token.type in [PLUS, MINUS]:
            op = self.current_token.type
            if op == PLUS:
                self.eat(PLUS)
                result += self.term()
            elif op == MINUS:
                self.eat(MINUS)
                result -= self.term()

        return result


def main():
    while True:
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
