# 05 — Ciclos Encadenados y Escala Likert

## Ciclo libre — cantidad con `integer`

Usar cuando el usuario ingresa cuántos tiene y los slots se desbloquean uno a uno
al llenar el anterior. Ideal para productos, servicios, actividades sin límite prefijado.

```python
# Paso 1 — cantidad primero (integer con constraint)
["integer","num_productos","¿Cuántos productos o servicios fabrica/comercializa?",
 "Ej: 3  (máximo 10)","yes",None,None,None,
 ". >= 1 and . <= 10","Ingrese un número entre 1 y 10",
 None,None,None,None],

# Paso 2 — slots encadenados
# Slot 1 — visible si num_productos >= 1
["text","producto_1","Producto 1: describe qué fabricas",
 "Ej: Jeans de mujer talla 6-16, camisetas estampadas",
 "yes","${num_productos} >= 1",None,None,
 "string-length(.) >= 3","La descripción debe tener al menos 3 caracteres",
 None,None,None,None],

# Slot 2 — visible si num_productos >= 2 Y producto_1 lleno
["text","producto_2","Producto 2: describe qué fabricas",
 "Ej: Jeans de mujer talla 6-16",
 "yes","${num_productos} >= 2 and string-length(${producto_1}) > 0",
 None,None,"string-length(.) >= 3","Mínimo 3 caracteres",
 None,None,None,None],

# Slot 3 — visible si num_productos >= 3 Y producto_2 lleno
["text","producto_3","Producto 3",
 "Ej: Jeans de mujer","yes",
 "${num_productos} >= 3 and string-length(${producto_2}) > 0",
 None,None,"string-length(.) >= 3","Mínimo 3 caracteres",
 None,None,None,None],
# ... mismo patrón hasta producto_10
```

### Condición de encadenamiento según tipo de campo

| Tipo del campo anterior | Condición para activar siguiente slot |
|---|---|
| `integer` / `decimal` | `${campo} > 0` |
| `text` | `string-length(${campo}) > 0` |
| `select_one` | `${campo} != ''` |

### Ciclo de pares (valor + texto)

```python
# Slot N requiere que ambos campos del par anterior estén llenos
["text","actividad_2","Actividad 2","Ej: Venta directa",
 "yes",
 "${num_actividades} >= 2 and ${ingreso_actividad_1} > 0 and string-length(${actividad_1}) > 0",
 None,None,"string-length(.) >= 3","Mínimo 3 caracteres",None,None,None,None],
```

---

## Ciclo declarado — cantidad con `select_one`

Usar cuando la cantidad tiene un rango fijo conocido (máx 3, máx 5, etc.) y se quiere
que el usuario declare cuántos tiene antes de llenar los detalles.
Ver patrón completo en `01-navegacion.md` (sección "Patrón de ciclo por cantidad declarada").

### Lista de cantidad (ejemplo máx 5)

```python
["num_5_l","0","0 — Ninguno"],
["num_5_l","1","1"],
["num_5_l","2","2"],
["num_5_l","3","3"],
["num_5_l","4","4"],
["num_5_l","5","5"],
```

---

## Ciclo de roles / personas

Para ítems donde cada slot tiene un `select_one` (no texto libre):

```python
["integer","num_trabajadores","¿Cuántas personas trabajan en la unidad productiva?",
 "Ej: 3","yes",None,None,None,
 ". >= 1 and . <= 15","Ingrese entre 1 y 15",None,None,None,None],

["select_one rol_persona_l","rol_persona_1",
 "Persona 1: ¿Cuál es su rol dentro de la unidad productiva?",
 "Ej: Socio, Empleado, Aprendiz",
 "yes","${num_trabajadores} >= 1",None,None,None,None,None,None,None,None],

# Para select_one: condición de encadenamiento usa != ''
["select_one rol_persona_l","rol_persona_2",
 "Persona 2: ¿Cuál es su rol?",
 None,"yes",
 "${num_trabajadores} >= 2 and ${rol_persona_1} != ''",
 None,None,None,None,None,None,None,None],
```

---

## Escala Likert 1–7

Todos los ítems de una escala van en un solo `field-list`.
Un `note` explica el rango antes de los ítems.
Cada ítem = `select_one likert_7` con `appearance = minimal`.

```python
# Bloque Likert — un field-list para toda la escala
["begin_group","bloque_likert_bienestar","Escala de bienestar",
 None,None, gatillo_bloque_anterior,"field-list",None,None,None,None,None,None,None],

["note","nota_lik",
 "Indique con qué frecuencia experimenta las siguientes situaciones. "
 "(1 = Nunca  →  7 = Muy frecuentemente)",
 None,None,None,None,None,None,None,None,None,None,None],

["select_one likert_7","lik_satisfaccion","Me siento satisfecho con mi vida",
 None,"yes",None,"minimal",None,None,None,None,None,None,None],
["select_one likert_7","lik_estres","Experimento situaciones de estrés",
 None,"yes",None,"minimal",None,None,None,None,None,None,None],
# ... todos los ítems de la escala juntos, sin dividir
["end_group",None,None,None,None,None,None,None,None,None,None,None,None,None],
```

### Choices estándar Likert 7

```python
["likert_7","1","1 — Nunca / Muy bajo"],
["likert_7","2","2"],
["likert_7","3","3"],
["likert_7","4","4 — A veces / Moderado"],
["likert_7","5","5"],
["likert_7","6","6"],
["likert_7","7","7 — Siempre / Muy alto"],
```

> Los ítems Likert son excepción a la regla de sub-bloques por tema — van todos juntos
> en un solo `field-list` porque la escala es una unidad conceptual.
