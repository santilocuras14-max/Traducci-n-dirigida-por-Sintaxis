# Cálculo de PRIMERO (F), SIGUIENTE (S) y PREDICCIÓN (P) para la gramática LL(1)
# La gramática se pasa como dict: {NT: [[simbolos...], ...]}
# Terminales: strings en minúscula/léxicos ('+', 'id', etc.); No terminales: en mayúscula.

EPS = 'ε'
END = '$'

def is_nt(sym: str) -> bool:
    return sym and sym[0].isupper()

def first_sets(G):
    F = {A: set() for A in G}
    changed = True
    while changed:
        changed = False
        for A, prods in G.items():
            for alpha in prods:
                if not alpha:  # epsilon
                    if EPS not in F[A]:
                        F[A].add(EPS); changed = True
                    continue
                nullable = True
                for X in alpha:
                    if is_nt(X):
                        before = len(F[A])
                        F[A] |= {t for t in F[X] if t != EPS}
                        if len(F[A]) != before:
                            changed = True
                        if EPS not in F[X]:
                            nullable = False
                            break
                    else:
                        if X not in F[A]:
                            F[A].add(X); changed = True
                        nullable = False
                        break
                if nullable:
                    if EPS not in F[A]:
                        F[A].add(EPS); changed = True
    return F

def follow_sets(G, start):
    FOL = {A: set() for A in G}
    FOL[start].add(END)
    F = first_sets(G)

    changed = True
    while changed:
        changed = False
        for A, prods in G.items():
            for alpha in prods:
                for i, B in enumerate(alpha):
                    if not is_nt(B): 
                        continue
                    beta = alpha[i+1:]
                    # FIRST(beta) sin epsilon
                    fbeta = set()
                    nullable = True
                    if not beta:
                        nullable = True
                    else:
                        for X in beta:
                            if is_nt(X):
                                fbeta |= {t for t in F[X] if t != EPS}
                                if EPS not in F[X]:
                                    nullable = False
                                    break
                            else:
                                fbeta.add(X)
                                nullable = False
                                break
                    before = len(FOL[B])
                    FOL[B] |= fbeta
                    if nullable:
                        FOL[B] |= FOL[A]
                    if len(FOL[B]) != before:
                        changed = True
    return FOL

def predict_sets(G, F, FOL):
    # PRED para cada producción A→α: FIRST(α) si epsilon∈FIRST(α) entonces agrega FOLLOW(A)
    P = {}
    for A, prods in G.items():
        for idx, alpha in enumerate(prods):
            key = (A, idx)
            first_alpha = set()
            if not alpha:
                first_alpha.add(EPS)
            else:
                nullable = True
                for X in alpha:
                    if is_nt(X):
                        first_alpha |= {t for t in F[X] if t != EPS}
                        if EPS not in F[X]:
                            nullable = False
                            break
                    else:
                        first_alpha.add(X)
                        nullable = False
                        break
                if nullable:
                    first_alpha.add(EPS)
            P[key] = set(first_alpha)
            if EPS in first_alpha:
                P[key].remove(EPS)
                P[key] |= FOL[A]
    return P
