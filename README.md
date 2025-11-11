# ETDS - Expresiones aritméticas (+, −, ×, ÷)

Implementación didáctica en Python de un **Esquema de Traducción Dirigida por la Sintaxis (ETDS)** para una **GIC** que soporta suma, resta, multiplicación y división, con **tabla de símbolos**, **AST decorado**, y cálculo de **conjuntos PRIMERO (F), SIGUIENTE (S) y PREDICCIÓN (P)**.

## Stack tecnológico
- Python ≥ 3.9
- Sin dependencias externas

## Estructura
```
src/
  lexer.py
  ast_nodes.py
  parser.py
  first_follow.py
  main.py
  __init__.py
docs/
  gramatica.md
  etds.md
examples/
  demo.txt
tests/
  smoke.sh
```

## Ejecutar (modo CLI)
```bash
python3 -m src.main examples/demo.txt
```
Salida esperada (resumen):
- Impresión de **conjuntos F, S y P**
- **AST decorado** por cada sentencia
- **Tabla de símbolos** consolidada al final

## ¿Qué cubre?
- Gramática LL(1) para asignaciones y expresiones aritméticas
- Cálculo automático de F, S y P a partir de la gramática
- Construcción del AST y **evaluación por atributos sintetizados**
- **ETDS** (acciones semánticas embebidas y versión limpia en `docs/etds.md`)

## Licencia
MIT
