INTEGER, PLUS, MINUS, EOF = "INTEGER", "PLUS", "MINUS", "EOF"


# Token: A token representing a part of the code
class Token:
    def __init__(self, type, value) -> None:
        self.type = type
        self.value = value

    def __str__(self) -> str:
        return f"Token({self.type},{self.value})"

    def __repr__(self) -> str:
        return self.__str__()


# Lexer: Take some input string and generate tokens from it
class Lexer:
    def __init__(self, code) -> None:
        self.code = code
        self.pos = 0
        self.current_char: None | str = self.code[self.pos]
        self.tokens = []

    def next_char(self):
        self.pos += 1
        if self.pos > len(self.code) - 1:
            self.current_char = None
        else:
            self.current_char = self.code[self.pos]

    def get_integer(self):
        digits = ""
        while self.current_char is not None and self.current_char.isdigit():
            digits += self.current_char
            self.next_char()

        return int(digits)

    def error(self, type: Exception = ValueError("Unknown token")):
        raise type

    def get_next_token(self) -> Token:
        while self.current_char is not None:
            if self.current_char.isspace():
                while self.current_char is not None and self.current_char.isspace():
                    self.next_char()
                continue

            if self.current_char.isdigit():
                return Token(INTEGER, self.get_integer())

            if self.current_char == "-":
                token = Token(MINUS, "-")
                self.next_char()
                return token

            if self.current_char == "+":
                token = Token(PLUS, "+")
                self.next_char()
                return token

            self.error()

        return Token(EOF, None)

    def lex(self):

        while self.current_char is not None:
            self.tokens.append(self.get_next_token())

        return self.tokens


# Parser: Takes in a stream of tokens and see if they follow syntax rule. If they do fine, else error out
class Parser:
    def __init__(self, lexer: Lexer) -> None:
        self.lexer = lexer
        self.current_token: Token | None = None

    def error(self, type: Exception):
        raise type

    # "Consume" or accept the token if it matches the expected token type or error out
    def eat(self, type):
        if self.current_token is not None:
            if self.current_token.type == type:
                token = self.lexer.get_next_token()
                self.current_token = token
                return token
            else:
                self.error(
                    SyntaxError(f"Expected a {type},got {self.current_token.type}")
                )

    # Term: Defines an INTEGER
    def term(self):
        return self.eat(INTEGER)


class Interpreter:
    def __init__(self, code: str) -> None:
        self.lexer = Lexer(code=code)
        self.parser = Parser(lexer=self.lexer)

    def expr(self):
        self.parser.current_token = self.lexer.get_next_token()
