from pytex.tokens import tokenize

if __name__ == "__main__":
    latex: str = "M = \\sqrt{5.3^2 + (1.45 * 2)^2}"
    print(tokenize(latex))
