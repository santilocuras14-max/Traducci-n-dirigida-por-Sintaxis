from typing import List, Dict, Tuple
from .lexer import lex, Token
from .ast_nodes import mk, AST

# Tabla de símbolos global (id → valor)
TS: Dict[str, float] = {}

class Parser:
    def __init__(self, tokens: List[Token]):
        self.tokens = tokens
        self.i = 0

    def la(self) -> Token:
        return self.tokens[self.i]

    def eat(self, ttype: str) -> Token:
        tok = self.la()
        if tok.type != ttype:
            raise SyntaxError(f"Se esperaba {ttype} y llegó {tok.type} en pos {tok.pos}")
        self.i += 1
        return tok

    # S → StmtList
    def S(self) -> AST:
        stmtlist = self.StmtList()
        return stmtlist  # nodo 'list'

    # StmtList → Stmt ';' StmtList | ε
    def StmtList(self) -> AST:
        children = []
        while self.la().type in ('ID','NUM','LP'):
            stmt = self.Stmt()
            self.eat('SC')
            children.append(stmt)
        return mk('list', *children)

    # Stmt → id '=' E | E
    def Stmt(self) -> AST:
        if self.la().type == 'ID':
            # mirar si viene '=' con lookahead
            tok_id = self.la()
            # Intento de asignación: mirar siguiente token
            # Guardar posición
            save_i = self.i
            self.i += 1
            if self.la().type == 'EQ':
                # Asignación
                self.i = save_i  # reset
                idtok = self.eat('ID')
                self.eat('EQ')
                e = self.E()
                TS[idtok.lexeme] = e.val  # acción semántica
                node = mk('assign', e, value=idtok.lexeme, val=e.val)
                return node
            else:
                # No era asignación; retroceder
                self.i = save_i
        # Stmt → E
        e = self.E()
        return e

    # E → T E'
    def E(self) -> AST:
        t = self.T()
        eprime = self.Ep(t.val, t)
        # combinar AST y valor
        if eprime.value is None:
            val = t.val
            node = t
        else:
            val = eprime.val
            node = mk('E', t, eprime, val=val)
        node.val = val
        return node

    # E' acumulando suma/resta
    def Ep(self, acc_val: float, left_node: AST) -> AST:
        ops = []
        val = acc_val
        children = []
        while self.la().type in ('PLUS','MINUS'):
            if self.la().type == 'PLUS':
                self.eat('PLUS')
                t = self.T()
                val = (val if val is not None else 0.0) + t.val
                children.append(mk('+', t, val=None))
            else:
                self.eat('MINUS')
                t = self.T()
                val = (val if val is not None else 0.0) - t.val
                children.append(mk('-', t, val=None))
        if not children:
            return mk('Ep', value=None, val=acc_val)  # marca vacío
        return mk('Ep', *children, value='ops', val=val)

    # T → F T'
    def T(self) -> AST:
        f = self.F()
        tprime = self.Tp(f.val, f)
        if tprime.value is None:
            val = f.val
            node = f
        else:
            val = tprime.val
            node = mk('T', f, tprime, val=val)
        node.val = val
        return node

    # T' acumulando mul/div
    def Tp(self, acc_val: float, left_node: AST) -> AST:
        val = acc_val
        children = []
        while self.la().type in ('MUL','DIV'):
            if self.la().type == 'MUL':
                self.eat('MUL')
                f = self.F()
                val = (val if val is not None else 1.0) * f.val
                children.append(mk('*', f))
            else:
                self.eat('DIV')
                f = self.F()
                if f.val == 0:
                    raise ZeroDivisionError("División por cero")
                val = (val if val is not None else 1.0) / f.val
                children.append(mk('/', f))
        if not children:
            return mk('Tp', value=None, val=acc_val)
        return mk('Tp', *children, value='ops', val=val)

    # F → '(' E ')' | num | id
    def F(self) -> AST:
        la = self.la()
        if la.type == 'LP':
            self.eat('LP')
            e = self.E()
            self.eat('RP')
            return mk('group', e, val=e.val)
        elif la.type == 'NUM':
            num = self.eat('NUM')
            return mk('num', value=num.value, val=num.value)
        elif la.type == 'ID':
            idtok = self.eat('ID')
            val = TS.get(idtok.lexeme, 0.0)
            return mk('id', value=idtok.lexeme, val=val)
        else:
            raise SyntaxError(f"Token inesperado {la.type} en F")

def parse(text: str) -> AST:
    tokens = list(lex(text))
    p = Parser(tokens)
    ast = p.S()
    eof = p.la()
    if eof.type != 'EOF':
        raise SyntaxError(f"Entrada no consumida desde pos {eof.pos}")
    return ast, TS
