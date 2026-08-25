# 00 — Estructura XLSForm ODK

## Las 3 hojas obligatorias

| Hoja | Propósito |
|---|---|
| `survey` | Todas las preguntas, grupos, cálculos y notas |
| `choices` | Listas de opciones para select_one y select_multiple |
| `settings` | Metadatos del formulario |

---

## Hoja `survey` — encabezados exactos (14 columnas)

```
type | name | label::Español | hint::Español | required | relevant | appearance | default |
constraint | constraint_message::Español | calculation | choice_filter | parameters | repeat_count
```

### Orden de los 14 valores por fila

```python
[
    type,                       # 1  str: tipo ODK (text, integer, select_one, etc.)
    name,                       # 2  str: identificador snake_case sin tildes
    label,                      # 3  str: texto visible al encuestado
    hint,                       # 4  str | None: instrucción adicional
    required,                   # 5  'yes' | 'no' | None
    relevant,                   # 6  str XPath | None (None = siempre visible)
    appearance,                 # 7  str | None: 'field-list', 'minimal', 'multiline'
    default,                    # 8  valor | None
    constraint,                 # 9  str XPath | None  ← solo expresiones, nunca texto
    constraint_message,         # 10 str | None        ← solo texto, nunca expresiones
    calculation,                # 11 str | None: para tipo 'calculate'
    choice_filter,              # 12 str | None: para cascada de choices
    parameters,                 # 13 str | None
    repeat_count,               # 14 str | None
]
```

> ⛔ **Error más frecuente**: poner el texto del mensaje en columna `constraint`
> y la expresión en `constraint_message`. Son opuestos — verificar siempre.

---

## Hoja `choices` — encabezados exactos

```
list_name | name | label
```

| Columna | Regla |
|---|---|
| `list_name` | Identificador de la lista, snake_case |
| `name` | Valor almacenado en BD — sin tildes, sin espacios, sin puntos |
| `label` | Texto visible al encuestado — puede tener tildes y caracteres especiales |

```python
# ✅ Correcto
["tipo_persona", "sas", "Sociedad por Acciones Simplificada (S.A.S.)"]

# ❌ Incorrecto — name con puntos y mayúsculas
["tipo_persona", "S.A.S.", "SAS"]
```

---

## Hoja `settings` — encabezados y valores fijos

```
form_title | form_id | version | default_language | style
```

| Campo | Valor |
|---|---|
| `default_language` | Siempre `Español` |
| `style` | Siempre **vacío** / `None` — nunca `pages` |
| `version` | Formato `YYYYMMDDnn` ej. `2025010201` |
| `form_id` | snake_case sin tildes ni espacios |

---

## Error de interpolación Python — usar SIEMPRE heredoc

Las expresiones ODK usan `${campo}` que Python interpreta como f-string vacías.
**Siempre ejecutar el script con heredoc `<< 'PYEOF'`:**

```bash
# ✅ CORRECTO — heredoc con comillas simples protege ${...}
python3 << 'PYEOF'
rows = [
    ["integer", "edad", "Edad", "Ej: 25", "yes", None, None, None,
     ". >= 0 and . <= 120", "Edad inválida", None, None, None, None],
]
PYEOF

# ❌ INCORRECTO — las llaves quedan vacías
python3 -c "rows = [['integer', 'edad', ..., '${edad} >= 0', ...]]"
```

---

## Tipos de pregunta ODK — tabla de decisión

| Situación en el instrumento | Tipo ODK |
|---|---|
| Opciones fijas, una respuesta | `select_one <lista>` |
| Opciones fijas, varias respuestas | `select_multiple <lista>` |
| Texto corto (nombre, cargo, descripción) | `text` |
| Texto largo (observaciones, motivaciones) | `text` + `appearance = multiline` |
| Número entero (cantidades, años, personas) | `integer` |
| Número con decimales (porcentajes, medidas) | `decimal` |
| Fecha | `date` |
| Sí / No | `select_one si_no` |
| Instrucción sin respuesta | `note` |
| Grupo de preguntas relacionadas | `begin_group` / `end_group` |
| Cálculo derivado (edad, doc_ok, dir_ok) | `calculate` |

---

## Reglas de `begin_group` y `end_group`

- Cada `begin_group` debe tener exactamente un `end_group` correspondiente
- Los `end_group` no llevan `name` ni `label` — todas las columnas en `None` excepto `type`
- Anidar grupos está permitido (sub-bloques dentro de secciones)
- Verificar balance: `count(begin_group) == count(end_group)`

```python
# begin_group completo
["begin_group", "sec_datos", "Sección 1: Datos personales",
 None, None, "${consentimiento} = 'si'", None, None, None, None, None, None, None, None]

# end_group — solo type, todo lo demás None
["end_group", None, None, None, None, None, None, None, None, None, None, None, None, None]
```

---

## Constraints comunes

| Tipo | `constraint` | `constraint_message` |
|---|---|---|
| Entero no negativo | `. >= 0` | `El valor no puede ser negativo` |
| Entero en rango | `. >= 0 and . <= 100` | `Ingrese un valor entre 0 y 100` |
| Solo números (texto) | `regex(., '^[0-9]+$')` | `Solo se permiten números` |
| Solo letras | `regex(., '^[a-zA-ZáéíóúÁÉÍÓÚñÑ ]+$')` | `Solo se permiten letras` |
| Porcentaje | `. >= 0 and . <= 100` | `Ingrese un porcentaje entre 0 y 100` |
| Texto mínimo 3 chars | `string-length(.) >= 3` | `La descripción debe tener al menos 3 caracteres` |
