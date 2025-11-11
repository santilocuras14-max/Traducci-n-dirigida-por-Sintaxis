# Gramática (GIC) para asignaciones y expresiones (forma LL(1))

Símbolos terminales: `id`, `num`, `=`, `+`, `-`, `*`, `/`, `(`, `)`, `;`  
No terminales: `S`, `StmtList`, `Stmt`, `E`, `E'`, `T`, `T'`, `F`  
Símbolo inicial: `S`

Producciones:

1. **S → StmtList**
2. **StmtList → Stmt ';' StmtList | ε**
3. **Stmt → id '=' E | E**
4. **E → T E'**
5. **E' → '+' T E' | '-' T E' | ε**
6. **T → F T'**
7. **T' → '*' F T' | '/' F T' | ε**
8. **F → '(' E ')' | num | id**

Observaciones:
- Esta forma (con primos) elimina recursión por la izquierda y es apta para análisis LL(1).
- La presencia de `Stmt → E` permite evaluar expresiones sueltas (sin asignación).
