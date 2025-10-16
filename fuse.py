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


class Number:
    def __init__(self, value) -> None:
        self.value = value

    def __str__(self) -> str:
        return f"Number({self.value})"

    def __repr__(self) -> str:
        return self.__str__()


class BinaryExpression:
    def __init__(
        self, left: "Number|BinaryExpression", op: str, right: "Number|BinaryExpression"
    ) -> None:
        self.left = left
        self.right = right
        self.op = op

    def __str__(self) -> str:
        return (
            f"BinaryOperation(\nleft={self.left},\nop={self.op},\nright={self.right})"
        )

    def __repr__(self) -> str:
        return self.__str__()

    def error(self, type: Exception = ValueError("Unknown token")):
        raise type


# Parser: Takes in a stream of tokens and see if they follow syntax rule. If they do fine, else error out
class Parser:
    def __init__(self, code: str) -> None:
        # Create an instance of a Lexer
        self.lexer = Lexer(code)
        # Get all the tokens stream
        self.tokens = self.lexer.lex()

        self.pos = 0
        self.current_token: Token = self.tokens[self.pos]

    def error(self, type: Exception = SyntaxError("Invalid syntax")):
        raise type

    def eat(self, type):
        if self.current_token.type == type:
            self.pos += 1
            if self.pos < len(self.tokens):
                self.current_token = self.tokens[self.pos]
            else:
                self.current_token = Token(EOF, None)
        else:
            self.error()

    def term(self):
        num = Number(self.current_token.value)
        self.eat(INTEGER)
        return num

    def expr(self):

        # Get left operand
        left = self.term()
        while self.current_token.type in (PLUS, MINUS):
            # get operator
            op = self.current_token
            self.eat(self.current_token.type)

            # get right operand
            right = self.term()

            # now use the entire expression as a left value
            left = BinaryExpression(left, op.value, right=right)

        return left


class Interpreter:
    def __init__(self, code: str) -> None:
        self.parser = Parser(code)
        self.ast = self.parser.expr()

    def walk_ast(self):
        print(self.ast)


def main():
    while True:
        try:
            text = input("calc>")

            if not text:
                continue

            interpreter = Interpreter(text)
            interpreter.walk_ast()

        except EOFError:
            break

        except KeyboardInterrupt:
            break


if __name__ == "__main__":
    main()
