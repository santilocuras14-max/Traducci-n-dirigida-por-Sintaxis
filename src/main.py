from .parser import parse, TS
from .first_follow import first_sets, follow_sets, predict_sets, EPS, END
from .lexer import lex
from .ast_nodes import AST

import sys, pathlib, json

GRAMMAR = {
    'S': [['StmtList']],
    'StmtList': [['Stmt',';','StmtList'], []],  # [] = ε
    'Stmt': [['id','=','E'], ['E']],
    'E': [['T','E\'']],
    'E\'': [['+','T','E\''], ['-','T','E\''], []],
    'T': [['F','T\'']],
    'T\'': [['*','F','T\''], ['/','F','T\''], []],
    'F': [['(','E',')'], ['num'], ['id']],
}

def show_sets():
    F = first_sets(GRAMMAR)
    S = follow_sets(GRAMMAR, 'S')
    P = predict_sets(GRAMMAR, F, S)
    print("=== CONJUNTOS PRIMERO (F) ===")
    for A,v in F.items():
        print(f"F({A}) = {sorted(v)}")
    print("\n=== CONJUNTOS SIGUIENTE (S) ===")
    for A,v in S.items():
        print(f"S({A}) = {sorted(v)}")
    print("\n=== CONJUNTOS PREDICCIÓN (P) ===")
    for (A,i), v in P.items():
        rhs = ' '.join(GRAMMAR[A][i]) if GRAMMAR[A][i] else 'ε'
        print(f"P({A} → {rhs}) = {sorted(v)}")
    print()

def print_decorated(ast: AST):
    print("=== AST DECORADO ===")
    # para cada hijo (sentencia) imprimir por separado si es lista
    if ast.tag == 'list':
        for idx, child in enumerate(ast.children, 1):
            print(f"\n-- Sentencia {idx} --")
            print(child.pretty())
    else:
        print(ast.pretty())
    print()

def main():
    if len(sys.argv) < 2:
        print("Uso: python -m src.main <archivo.txt>")
        sys.exit(1)
    path = pathlib.Path(sys.argv[1])
    text = path.read_text(encoding='utf-8')
    show_sets()
    ast, _ = parse(text)
    print_decorated(ast)
    print("=== TABLA DE SÍMBOLOS ===")
    items = sorted(TS.items())
    for k,v in items:
        print(f"{k} = {v}")

if __name__ == '__main__':
    main()
