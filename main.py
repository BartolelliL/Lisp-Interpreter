# Lisp Interpreter
import math
import operator as op

Symbol = str  # A Scheme Symbol is implemented as a Python str
Number = (int, float)  # A Scheme Number is implemented as a Python int or float
Atom = (Symbol, Number)  # A Scheme Atom is a Symbol or Number
List = list  # A Scheme List is implemented as a Python list
Exp = (Atom, List)  # A Scheme expression is an Atom or List
Env = dict  # A Scheme environment (defined below)


# is a mapping of {variable: value}


# program ➡ parse ➡ abstract-syntax-tree ➡ eval ➡ result

# Example code: (begin (define r 10) (* pi (* r r)))
def tokenize(chars: str) -> list:
    return chars.replace("(", " ( ").replace(")", " ) ").split()


def parse(program: str) -> Exp:
    """Read a Scheme expression from a string."""
    return read_from_tokens(tokenize(program))


def read_from_tokens(tokens: list) -> Exp:
    if len(tokens) == 0:
        raise EOFError("unexpected EOF")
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
    try:
        return int(token)
    except ValueError:
        try:
            return float(token)
        except ValueError:
            return Symbol(token)


# Test the above: print(parse("(begin (define r 10) (* pi (* r r)))"))

def standard_env() -> Env:
    """An environment with some Scheme standard procedures."""
    env = Env()
    env.update(vars(math))  # sin, cos, sqrt, pi, ...
    env.update({
        '+': op.add, '-': op.sub, '*': op.mul, '/': op.truediv,
        '>': op.gt, '<': op.lt, '>=': op.ge, '<=': op.le, '=': op.eq,
        'abs': abs,
        'append': op.add,
        'apply': lambda proc, args: proc(*args),
        'begin': lambda *x: x[-1],
        'car': lambda x: x[0],
        'cdr': lambda x: x[1:],
        'cons': lambda x, y: [x] + y,
        'eq?': op.is_,
        'expt': pow,
        'equal?': op.eq,
        'length': len,
        'list': lambda *x: List(x),
        'list?': lambda x: isinstance(x, List),
        'map': map,
        'max': max,
        'min': min,
        'not': op.not_,
        'null?': lambda x: x == [],
        'number?': lambda x: isinstance(x, Number),
        'print': print,
        'procedure?': callable,
        'round': round,
        'symbol?': lambda x: isinstance(x, Symbol),
    })
    return env


global_env = standard_env()

def eval(x: Exp, env=global_env) -> Exp:
    if isinstance(x, Symbol):
        # Referenza a variabili, cerca keywords nell env
        return env[x]
    elif isinstance(x, Number): # const int
        return x
    elif x[0] == "if": # conditional
        (_, test, conseq, alt) = x
        exp = (conseq if eval(test, env) else alt)
        return eval(exp, env)
    elif x[0] == "define": # Definizioni
        (_, symbol, exp) = x
        env[symbol] = eval(exp, env)
        # env[symbol] crea nell env una chiave di nome 'symbol'
        # con valore associato che è identificato con la ricorsione
        # eval per il check di ognuna delle 5 condizioni
    else:
        proc = eval(x[0], env)
        args = [eval(arg, env) for arg in x[1:]]
        return proc(*args)

# Test the above: print(eval(parse("(begin (define r 10) (* pi (* r r)))")))

def repl(prompt="lis.py> "):
    """A prompt-read-eval-print loop."""
    while True:
        try:
            val = eval(parse(input(prompt)))
            if val is not None:
                print(schemestr(val))
        except EOFError:
            continue


def schemestr(exp):
    """Convert a Python object back into a Scheme-readable string."""
    if isinstance(exp, List):
        return "(" + " ".join(map(schemestr, exp)) + ")"
    else:
        return str(exp)

# Test: repl()
repl()