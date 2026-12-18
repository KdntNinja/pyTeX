from dataclasses import dataclass
import re


# AST Nodes
@dataclass
class Expr:
    pass


@dataclass
class Number(Expr):
    value: float


@dataclass
class Symbol(Expr):
    name: str


@dataclass
class UnaryOp(Expr):
    op: str
    operand: Expr


@dataclass
class BinaryOp(Expr):
    op: str
    left: Expr
    right: Expr


@dataclass
class Power(Expr):
    base: Expr
    exponent: Expr


@dataclass
class Subscript(Expr):
    base: Expr
    sub: Expr


@dataclass
class Fraction(Expr):
    num: Expr
    den: Expr


@dataclass
class Sqrt(Expr):
    under: Expr


# Tokenizer
TOKEN_SPEC = [
    ("CMD", r"\\[a-zA-Z]+"),
    ("NUM", r"\d+(?:\.\d+)?"),
    ("ID", r"[a-zA-Z]"),
    ("LBRACE", r"\{"),
    ("RBRACE", r"\}"),
    ("LPAREN", r"\("),
    ("RPAREN", r"\)"),
    ("CARET", r"\^"),
    ("SUB", r"_"),
    ("OP", r"[+\-*/]"),
    ("WS", r"\s+"),
]
TOKEN_RE = re.compile(
    "|".join(f"(?P<{name}>{pattern})" for name, pattern in TOKEN_SPEC)
)


def tokenize(text: str) -> list[tuple[str, str]]:
    tokens = []
    for match in TOKEN_RE.finditer(text):
        kind = match.lastgroup
        if kind != "WS":
            tokens.append((kind, match.group()))
    tokens.append(("EOF", ""))
    return tokens
