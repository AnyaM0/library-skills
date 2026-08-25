# 01 — Navegación Sección a Sección y Sub-bloques

## Principio fundamental

**La sección N+1 se habilita ÚNICAMENTE cuando la sección N está completamente terminada.**

Esto significa:
- ✅ Todas las preguntas `required = yes` respondidas
- ✅ Todos los constraints pasados (formato, rango, coherencia)
- ✅ Todos los campos de texto con contenido válido (no solo espacios o símbolos)
- ✅ Todos los `relevant` activos completos
- ✅ Todos los repeats obligatorios terminados

⛔ **No basta con que el campo "tenga algo". El dato debe ser válido.**

---

## Arquitectura de completitud — dos capas

### Capa 1 — Validación en campo (constraint)

Cada campo individual valida su propio contenido. Ver tabla completa en `02-tipos-hints-appearance.md`.

Ejemplos críticos:

| Campo | Constraint real (no solo "tiene valor") |
|---|---|
| `text` de nombre | `not(regex(., '[0-9]')) and string-length(normalize-space(.)) > 0` |
| `text` de libre escritura | `string-length(normalize-space(.)) >= 2` |
| `integer` celular | `string-length(string(.)) = 10` |
| `email` | `regex(., '^[^@]+@[^@]+\.[^@]+$')` |
| `integer` edad | `. >= 0 and . <= 120` |
| `decimal` porcentaje | `. >= 0 and . <= 100` |

> `normalize-space(.)` elimina espacios al inicio, final y duplicados — bloquea texto basura de solo espacios.

### Capa 2 — Calculate de completitud de sección (`secN_ok`)

Cada sección tiene un `calculate` que devuelve `'1'` solo cuando **todos** sus campos visibles y válidos están completos. Este calculate es el gatillo real para la sección siguiente.

**Patrón del calculate:**

```python
# Al final de cada sección (antes del end_group), agregar:
["calculate", "sec1_ok", None, None, None, None, None, None, None, None,
 "if("
 "  string-length(normalize-space(${nombres})) > 0 and "
 "  not(regex(${nombres}, '[0-9]')) and "
 "  string-length(normalize-space(${apellidos})) > 0 and "
 "  ${genero} != '' and "
 "  ${tipo_doc} != '' and "
 "  ${num_doc_ok} = '1' and "           # <- validate auxiliar de documento
 "  string-length(string(${celular})) = 10"
 ", '1', '0')",
 None, None, None],
```

**El `relevant` del `begin_group` de la sección siguiente depende de este calculate:**

```python
["begin_group", "sec_datos_economicos", "Sección 2: Datos Económicos",
 None, None,
 "${sec1_ok} = '1'",   # <- única condición de apertura
 None, None, None, None, None, None, None, None],
```

**Ventaja vs. gatillo inline:** el calculate centraliza la lógica de completitud. Si se agrega un campo a la sección, solo se actualiza el calculate — no cada `relevant` que dependa de la sección.

---

## Construir el calculate `secN_ok`

Para cada sección, incluir en el calculate **todos los campos que deben estar completos**:

### Fragmento XPath por tipo de campo

| Tipo | Fragmento en el calculate |
|---|---|
| `text` libre | `string-length(normalize-space(${campo})) > 0` |
| `text` nombre / apellido | `string-length(normalize-space(${campo})) > 0 and not(regex(${campo}, '[0-9]'))` |
| `integer` / `decimal` | `${campo} != '' and string(number(${campo})) != 'NaN'` |
| `select_one` | `${campo} != ''` |
| `select_multiple` | `string-length(${campo}) > 0` |
| `date` | `${campo} != ''` |
| Calculate auxiliar (`num_doc_ok`, `dir_ok`, etc.) | `${campo} = '1'` |
| Campo con `relevant` condicional | `(not(${condicion_del_relevant}) or <validacion_del_campo>)` |

### Regla para campos condicionales (visible solo en ciertos casos)

Un campo condicional solo entra al calculate si está visible:

```python
# Ejemplo: campo_extra solo visible si tipo = 'otro'
"(${tipo} != 'otro' or string-length(normalize-space(${campo_extra})) > 0)"
```

Si el campo no está visible (`tipo != 'otro'`), la condición es verdadera automáticamente.
Si está visible (`tipo = 'otro'`), exige que esté completo.

### Campos que NO van en el calculate

- `note` (no captura dato)
- `calculate` no auxiliares (son derivados, no input del usuario)
- Campos con `required = no` y sin lógica que los exija

---

## Ejemplo completo — Sección 1 con calculate `sec1_ok`

```python
rows_survey = [

# ── Sección 1 ──────────────────────────────────────────────────────────────
["begin_group","sec_identificacion","Sección 1: Identificación",
 None, None, "${formulario_activo} = '1'", None, None, None, None, None, None, None, None],

  # Sub-bloque nombres — label None para evitar "» » Nombres y apellidos" en Enketo
  # Si se quiere título visible: usar note con **negrilla** dentro del grupo
  ["begin_group","bloque_nombres",None,
   None, None, "${formulario_activo} = '1'", "field-list", None, None, None, None, None, None, None],
  ["text","nombres","Nombres completos",
   "Escriba sus nombres completos","yes",None,None,None,
   "not(regex(., '[0-9]')) and string-length(normalize-space(.)) > 0",
   "Solo letras, sin números",None,None,None,None],
  ["text","apellidos","Apellidos completos",
   "Escriba sus apellidos completos","yes",None,None,None,
   "not(regex(., '[0-9]')) and string-length(normalize-space(.)) > 0",
   "Solo letras, sin números",None,None,None,None],
  ["end_group",None,None,None,None,None,None,None,None,None,None,None,None,None],

  # Sub-bloque documento — label None
  ["begin_group","bloque_doc",None,
   None, None,
   "string-length(normalize-space(${nombres})) > 0 and string-length(normalize-space(${apellidos})) > 0",
   "field-list", None, None, None, None, None, None, None],
  ["select_one tipo_doc_l","tipo_doc","Tipo de documento",
   None,"yes",None,"minimal",None,None,None,None,None,None,None],
  ["integer","num_doc","Número de documento",
   "Sin puntos ni comas","yes","${tipo_doc} != ''",None,None,
   ". > 0","Ingrese un número válido",None,None,None,None],
  ["calculate","num_doc_ok",None,None,None,None,None,None,None,None,
   "if(${tipo_doc} = 'cc' and string-length(string(${num_doc})) >= 6 and string-length(string(${num_doc})) <= 10, '1', if(${tipo_doc} = 'ti' and string-length(string(${num_doc})) >= 10 and string-length(string(${num_doc})) <= 11, '1', '0'))",
   None,None,None],
  ["end_group",None,None,None,None,None,None,None,None,None,None,None,None,None],

  # Calculate de completitud — AL FINAL DE LA SECCIÓN, ANTES DEL end_group PRINCIPAL
  ["calculate","sec1_ok",None,None,None,None,None,None,None,None,
   "if("
   "string-length(normalize-space(${nombres})) > 0 and "
   "not(regex(${nombres}, '[0-9]')) and "
   "string-length(normalize-space(${apellidos})) > 0 and "
   "not(regex(${apellidos}, '[0-9]')) and "
   "${tipo_doc} != '' and "
   "${num_doc_ok} = '1'"
   ", '1', '0')",
   None,None,None],

["end_group",None,None,None,None,None,None,None,None,None,None,None,None,None],

# ── Sección 2 — solo abre si sec1_ok = '1' ─────────────────────────────────
["begin_group","sec_economica","Sección 2: Datos Económicos",
 None, None, "${sec1_ok} = '1'", None, None, None, None, None, None, None, None],
# ...
["end_group",None,None,None,None,None,None,None,None,None,None,None,None,None],

]
```

---

## Patrón de progresión en secciones con repeats

Si la sección contiene un `begin_repeat` obligatorio, el `secN_ok` debe incluir una validación de que el repeat tiene al menos una instancia completa:

```python
# Agregar al calculate secN_ok:
"${repeat_nombre_count} >= 1 and ${ultima_instancia_campo_key} != ''"
```

Donde `repeat_nombre_count` es un `calculate` que usa `count(${nombre_del_repeat})`.

---

## Arquitectura de sub-bloques `field-list`

### Cuándo dividir una sección

| Condición | Acción |
|---|---|
| Sección ≤ 5 preguntas | Un solo `begin_group` sin sub-bloques |
| Sección > 5 preguntas, temas distintos | Dividir en sub-bloques `field-list` — uno por tema |
| Sección > 5 preguntas, mismo tema (Likert) | Un solo `field-list` |

> `field-list` muestra TODAS las preguntas del grupo en una sola pantalla.
> Usarlo solo en sub-bloques pequeños (2–6 preguntas del mismo tema).

### Regla absoluta de `relevant` en grupos

**Todo `begin_group` debe tener `relevant`** — incluyendo secciones principales, sub-bloques y sub-árboles condicionales. Un `begin_group` con `relevant = None` es error de construcción — el script de verificación lo detecta y falla.

### Patrón de cadena entre sub-bloques

Cada sub-bloque se activa cuando el sub-bloque anterior está completo (sus últimos campos requeridos tienen valor válido):

```python
# Sub-bloque 1 — label None (evita "» » Composición del hogar" en Enketo)
["begin_group","bloque_s2a",None,
 None, None, "${sec1_ok} = '1'", "field-list", None, None, None, None, None, None, None],
["integer","num_personas","¿Cuántas personas viven en el hogar?",
 "Ingrese un número entre 1 y 20","yes",None,None,None,
 ". >= 1 and . <= 20","Entre 1 y 20 personas",None,None,None,None],
["select_one tipo_vivienda_l","tipo_vivienda","Tipo de vivienda",
 None,"yes",None,None,None,None,None,None,None,None,None],
["end_group",None,None,None,None,None,None,None,None,None,None,None,None,None],

# Sub-bloque 2 — label None
["begin_group","bloque_s2b",None,
 None, None,
 "${sec1_ok} = '1' and "
 "${num_personas} != '' and string(number(${num_personas})) != 'NaN' and "
 "${tipo_vivienda} != ''",
 "field-list", None, None, None, None, None, None, None],
# ...
["end_group",None,None,None,None,None,None,None,None,None,None,None,None,None],
```

---

## Patrón de ciclo por cantidad declarada (slots `field-list`)

```python
# Pregunta de cantidad
["select_one num_x_l","num_items","¿Cuántos ítems tiene?",
 None,"yes", "${sec_anterior_ok} = '1'", "minimal", None, None, None, None, None, None, None],

# Slot 1 — label None (título opcional como note dentro del grupo)
["begin_group","bloque_item_1",None,
 None, None, "${num_items} >= '1'", "field-list", None, None, None, None, None, None, None],
["text","item_d1","Descripción del ítem 1",
 "Describa el ítem con detalle","yes",None,None,None,
 "string-length(normalize-space(.)) >= 3","Mínimo 3 caracteres",None,None,None,None],
["decimal","item_v1","Valor del ítem 1 (COP)",
 "Ej: 500000","yes",None,None,None,
 ". > 0","Ingrese un valor positivo",None,None,None,None],
["end_group",None,None,None,None,None,None,None,None,None,None,None,None,None],

# Slot 2 — label None
["begin_group","bloque_item_2",None,
 None, None,
 "${num_items} >= '2' and "
 "string-length(normalize-space(${item_d1})) >= 3 and "
 "${item_v1} != '' and ${item_v1} > 0",
 "field-list", None, None, None, None, None, None, None],
# ... mismo patrón
["end_group",None,None,None,None,None,None,None,None,None,None,None,None,None],
```
