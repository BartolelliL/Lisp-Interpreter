# Lisp Interpreter

Symbol = str              # A Scheme Symbol is implemented as a Python str
Number = (int, float)     # A Scheme Number is implemented as a Python int or float
Atom   = (Symbol, Number) # A Scheme Atom is a Symbol or Number
List   = list             # A Scheme List is implemented as a Python list
Exp    = (Atom, List)     # A Scheme expression is an Atom or List
Env    = dict             # A Scheme environment (defined below)
                          # is a mapping of {variable: value}

# Example code: (begin (define r 10) (* pi (* r r)))
def tokenize(chars: str) -> list:
    return chars.replace("(", " ( ").replace(")", " ) ").split()

def parse(program: str) -> Exp:
    """Read a Scheme expression from a string."""
    return read_from_tokens(tokenize(program))

def read_from_tokens(tokens: list) -> Exp:
    if len(tokens) == 0:
        raise SyntaxError("unexpected EOF")
    token = tokens.pop(0)
    if token == "(":
        l = []
        while tokens[0] != ")":
            l.append(read_from_tokens(tokens))
        tokens.pop(0)
        return l
    elif token == ")":
        raise SyntaxError(f"unexpected )")
    else:
        return atom(token)


def atom(token: str) -> Atom:
    try: return int(token)
    except ValueError:
        try: return float(token)
        except ValueError:
            return Symbol(token)

print(parse("(begin (define r 10) (* pi (* r r)))"))