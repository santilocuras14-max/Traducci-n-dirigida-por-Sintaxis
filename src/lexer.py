import re
from dataclasses import dataclass

@dataclass
class Token:
    type: str
    lexeme: str
    value: float | None
    pos: int

TOKEN_SPEC = [
    ('NUM',    r'\d+(\.\d+)?'),
    ('ID',     r'[A-Za-z_][A-Za-z0-9_]*'),
    ('EQ',     r'='),
    ('PLUS',   r'\+'),
    ('MINUS',  r'-'),
    ('MUL',    r'\*'),
    ('DIV',    r'/'),
    ('LP',     r'\('),
    ('RP',     r'\)'),
    ('SC',     r';'),
    ('SKIP',   r'[ \t\r\n]+'),
    ('MISMATCH', r'.'),
]

master = re.compile('|'.join(f'(?P<{t}>{p})' for t,p in TOKEN_SPEC))

def lex(text: str):
    pos = 0
    for m in master.finditer(text):
        kind = m.lastgroup
        lexeme = m.group()
        if kind == 'SKIP':
            pass
        elif kind == 'NUM':
            yield Token('NUM', lexeme, float(lexeme), pos)
        elif kind == 'ID':
            yield Token('ID', lexeme, None, pos)
        elif kind == 'EQ':
            yield Token('EQ', lexeme, None, pos)
        elif kind == 'PLUS':
            yield Token('PLUS', lexeme, None, pos)
        elif kind == 'MINUS':
            yield Token('MINUS', lexeme, None, pos)
        elif kind == 'MUL':
            yield Token('MUL', lexeme, None, pos)
        elif kind == 'DIV':
            yield Token('DIV', lexeme, None, pos)
        elif kind == 'LP':
            yield Token('LP', lexeme, None, pos)
        elif kind == 'RP':
            yield Token('RP', lexeme, None, pos)
        elif kind == 'SC':
            yield Token('SC', lexeme, None, pos)
        else:
            raise SyntaxError(f'Caracter inesperado {lexeme!r} en {pos}')
        pos = m.end()
    yield Token('EOF', '', None, pos)
