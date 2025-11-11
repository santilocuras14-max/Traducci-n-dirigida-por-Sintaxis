# ETDS — Esquema de Traducción Dirigida por la Sintaxis

## Atributos
- **Sintetizados**:
  - `val` en `E, E', T, T', F`: valor numérico de la subexpresión.
  - `node` en todos los no terminales: referencia al nodo de AST construido.
- **Estructuras globales**:
  - `TS`: tabla de símbolos (diccionario `id → valor`)

## SDD (Definición de Atributos) resumida
Usamos una gramática de acciones (pseudocódigo). `mk(op, hijos...)` crea nodos; `eval(op, ...)` evalúa; `TS` es la tabla de símbolos:

1. `S → StmtList`
   - `{ S.node = StmtList.node }`

2. `StmtList → Stmt ';' StmtList`
   - `{ StmtList.node = mk('list', Stmt.node, StmtList.node) }`
   - Imprimir AST del `Stmt` luego de construirlo (ver implementación)

   `StmtList → ε`
   - `{ StmtList.node = mk('list') }`

3. `Stmt → id '=' E`
   - `{ Stmt.node = mk('assign', id.lexeme, E.node)
        TS[id.lexeme] = E.val
        Stmt.val = E.val }`

   `Stmt → E`
   - `{ Stmt.node = E.node
        Stmt.val = E.val }`

4. `E → T E'`
   - `{ E.node = mk('E', T.node, E'.node)
        E.val = combine(T.val, E'.ops) }`

5. `E' → '+' T E'`
   - `{ E'.ops = prepend(('+', T.val), E'.ops) ; E'.node = mk('+', T.node, E'.node) }`

   `E' → '-' T E'`
   - `{ E'.ops = prepend(('-', T.val), E'.ops) ; E'.node = mk('-', T.node, E'.node) }`

   `E' → ε`
   - `{ E'.ops = [] ; E'.node = mk('ε') }`

6. `T → F T'`
   - `{ T.node = mk('T', F.node, T'.node)
        T.val = combine(F.val, T'.ops) }`

7. `T' → '*' F T'`
   - `{ T'.ops = prepend(('*', F.val), T'.ops) ; T'.node = mk('*', F.node, T'.node) }`

   `T' → '/' F T'`
   - `{ T'.ops = prepend(('/', F.val), T'.ops) ; T'.node = mk('/', F.node, T'.node) }`

   `T' → ε`
   - `{ T'.ops = [] ; T'.node = mk('ε') }`

8. `F → '(' E ')'`
   - `{ F.node = E.node ; F.val = E.val }`

   `F → num`
   - `{ F.node = mk('num', num.value) ; F.val = num.value }`

   `F → id`
   - `{ F.node = mk('id', id.lexeme) ; F.val = TS.get(id.lexeme, 0) }`

> Nota: En el código, `combine` pliega la lista de operaciones a la izquierda para obtener `val`, preservando la precedencia (E/T separan +− de */).

## ETDS (acciones integradas)
- Acciones se implementan en el parser LL(1) mediante llamadas al constructor de AST y evaluaciones inmediatas.
- Se imprime el **AST decorado** (nombre de nodo + valor sintetizado si aplica) tras cada `Stmt`.

Ver implementación en `src/parser.py`.
