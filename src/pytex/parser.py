from .tokens import *

PAIRS = {"LBRACE": "RBRACE", "LPAREN": "RPAREN"}
IMPLICIT_STAR = {"NUM", "ID", "CMD", "LPAREN"}


class Parser:
    def __init__(self, tokens: list[tuple[str, str]]):
        self.tokens = tokens
        self.pos = 0

    def match(self, kind: str, *vals: str) -> str | None:
        k, v = self.tokens[self.pos]
        if k == kind and (not vals or v in vals):
            self.pos += 1
            return v
        return None

    def expect(self, kind: str) -> str:
        k, v = self.tokens[self.pos]
        if k != kind:
            raise SyntaxError(f"Expected {kind}, got {(k, v)}")
        self.pos += 1
        return v

    def parse(self) -> Expr:
        node = self.parse_additive()
        if self.tokens[self.pos][0] != "EOF":
            raise SyntaxError(f"Unexpected token: {self.tokens[self.pos]}")
        return node

    def parse_additive(self) -> Expr:
        node = self.parse_multiplicative()
        while op := self.match("OP", "+", "-"):
            node = BinaryOp(op, node, self.parse_multiplicative())
        return node

    def parse_multiplicative(self) -> Expr:
        node = self.parse_script()
        while True:
            if op := self.match("OP", "*", "/"):
                node = BinaryOp(op, node, self.parse_script())
            elif self.tokens[self.pos][0] in IMPLICIT_STAR:
                node = BinaryOp("*", node, self.parse_script())
            else:
                return node

    def parse_script(self) -> Expr:
        node = self.parse_unary()
        while self.tokens[self.pos] in ("CARET", "SUB"):
            kind, _ = self.tokens[self.pos]
            self.pos += 1
            target = self.parse_atom()
            node = Power(node, target) if kind == "CARET" else Subscript(node, target)
        return node

    def parse_unary(self):
        if op := self.match("OP", "+", "-"):
            return UnaryOp(op, self.parse_unary())
        return self.parse_atom()

    def parse_atom(self):
        kind, val = self.tokens[self.pos]
        if kind in PAIRS:
            self.pos += 1
            expr = self.parse_additive()
            self.expect(PAIRS[kind])
            return expr

        self.pos += 1
        match kind:
            case "NUM":
                return Number(float(val))
            case "ID":
                return Symbol(val)
            case "CMD":
                if val == "\\frac":
                    return Fraction(self.parse_atom(), self.parse_atom())
                if val == "\\sqrt":
                    return Sqrt(self.parse_atom())
                return Symbol(val[1:])
            case _:
                raise SyntaxError(f"Unexpected token: {(kind, val)}")
