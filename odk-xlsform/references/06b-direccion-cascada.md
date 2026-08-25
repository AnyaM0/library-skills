# 06b — Módulo Opcional: Dirección en Cascada (territorios planificados)

## Módulo B — Dirección en cascada (territorios planificados)

### ⚠️ Regla de activación — PREGUNTAR SIEMPRE (dos preguntas)

Cuando el usuario mencione **Territorio A** (Territorio A, Ciudad A) o **Territorio B** (Territorio B, Ciudad B), hacer **siempre estas dos preguntas antes de aplicar**:

**Pregunta 1 — ¿Usar el módulo?**
> *"¿Quieres usar el módulo de dirección estructurada por territorio? Es el formato estándar para estos territorios, pero no es obligatorio."*

Si no → usar campo de texto libre `dir_libre` normal. No aplicar este módulo.

**Pregunta 2 — ¿Territorio A, Territorio B o ambos?** (solo si dijo sí a la pregunta 1)
> *"¿El formulario aplica solo para Territorio A (Ciudad A), solo para Territorio B (Ciudad B), o para ambos?"*

La respuesta determina qué choices se incluyen y si el campo `ciudad_reside` tiene sentido:

| Respuesta | Acción |
|---|---|
| Solo Territorio A | Incluir solo choices de Territorio A. **Omitir `ciudad_reside`** — no tiene sentido elegir ciudad si solo hay una. Fijar `ciudad_reside = 'ciudad_a'` con `calculate` oculto. |
| Solo Territorio B | Incluir solo choices de Territorio B. **Omitir `ciudad_reside`**. Fijar `ciudad_reside = 'ciudad_b'` con `calculate` oculto. |
| Ambos | Incluir choices de Territorio A + Territorio B + `otro`. Mostrar `ciudad_reside` como `select_one` visible. |

> ⛔ Si el usuario no especifica, **preguntar** — no asumir. El formulario más común de la organización es para un solo territorio.

Los demás formularios (sin mención de Territorio A o Territorio B) usan campo de texto libre para dirección, sin preguntar.

---

### Lógica de territorios

El módulo cubre **dos territorios la organización** con cascadas propias:

| Territorio | Ciudad | Cascada |
|---|---|---|
| `terr_a` — Territorio A | Ciudad A | ciudad → territorio → etapa → [manzana o terraza] → [torre] → lote/predio |
| `terr_b` — Territorio B | Ciudad B | ciudad → territorio → etapa → [manzana] → [torre o terraza] → lote/predio |
| `otro` — Fuera de la organización | Cualquiera | ciudad → territorio → texto libre |

### Estructura de la cascada

La cascada tiene **6 niveles con filtros encadenados**:

```
ciudad_reside
  └── territorio_reside  [filter: filter_ciudad=${ciudad_reside}]
        └── etapa_reside  [filter: filter_territorio=${territorio_reside}]
              ├── manzana_reside  [filter: filter_etapa=${etapa_reside}]  ← solo algunas etapas
              ├── terraza_reside  [filter: filter_manzana=${manzana_reside} or filter_etapa=${etapa_reside}]
              ├── torre_reside    [filter: filter_manzana=${manzana_reside} or filter_etapa=${etapa_reside}]
              └── lotep_reside    [filter: filter_manzana=${manzana_reside} or filter_etapa=${etapa_reside}]
```

**Etapas que tienen manzana** (las que se subdividen):
`Etapa 1, Etapa 2, Etapa 3` — ajustar a la nomenclatura real del proyecto

**Etapas que tienen terraza** (después de manzana o directo):
`Etapa 4, Etapa 5` — ajustar a la nomenclatura real del proyecto

**Etapas que tienen torre** (después de manzana o directas):
`Etapa 6, Etapa 7` — ajustar a la nomenclatura real del proyecto

---

### Campos survey — copiar exactamente

```python
# ─── SURVEY ROWS ───────────────────────────────────────────────────────────────
# Columnas: type | name | label | hint | required | relevant | appearance |
#           default | constraint | constraint_message | calculation | choice_filter | parameters | repeat_count

# Ciudad de residencia
# ⚠️ SOLO incluir si el módulo cubre AMBOS territorios (Territorio A + Territorio B).
# Si el formulario es solo Territorio A → usar calculate oculto: ["calculate","ciudad_reside",None,None,None,None,None,None,None,None,"'ciudad_a'",None,None,None]
# Si el formulario es solo Territorio B → usar calculate oculto: ["calculate","ciudad_reside",None,None,None,None,None,None,None,None,"'ciudad_b'",None,None,None]
# Si es AMBOS → usar el select_one visible:
["select_one ciudad", "ciudad_reside",
 "* ¿En qué ciudad reside?",
 None, "true", None, None, None, None, None, None, None, None, None],

# Territorio (filtrado por ciudad)
["select_one territorio", "territorio_reside",
 "* Seleccione el territorio donde usted reside actualmente",
 None, "true", "${ciudad_reside}!=''", None, None, None, None, None,
 "filter_ciudad=${ciudad_reside} or filter_ciudad='otro'", None, None],

# Especificar si elige "Otro"
["text", "otro_territorio_esp",
 "Especifique el otro territorio:",
 None, "true", "selected(${territorio_reside}, 'otro')",
 None, None, "not(regex(., '.*[0-9].*'))",
 "El formato ingresado no es válido. Por favor, revisa los datos e intenta nuevamente",
 None, None, None, None],

# Etapa (filtrada por territorio)
["select_one etapa", "etapa_reside",
 "* Seleccione la etapa donde usted reside actualmente",
 None, "true",
 "${territorio_reside}!='' and ${territorio_reside}!='otro'",
 "minimal", None, None, None, None,
 "filter_territorio=${territorio_reside}", None, None],

# Manzana — solo etapas que la tienen
["select_one manzana", "manzana_reside",
 "* Seleccione el manzana donde usted reside actualmente",
 None, "true",
 "${etapa_reside}='Etapa' or ${etapa_reside}='Etapa' or ${etapa_reside}='Etapa' "
 "or ${etapa_reside}='Etapa' or ${etapa_reside}='Etapa' or ${etapa_reside}='Etapa' "
 "or ${etapa_reside}='Etapa' or ${etapa_reside}='Etapa' or ${etapa_reside}='Etapa' "
 "or ${etapa_reside}='Etapa' or ${etapa_reside}='I Etapa' or ${etapa_reside}='Etapa ejemplo'",
 "minimal", None, None, None, None,
 "filter_etapa=${etapa_reside}", None, None],

# Terraza — etapas con subdivisión por terraza
["select_one terraza", "terraza_reside",
 "* Seleccione terraza donde usted reside actualmente",
 None, "true",
 "${etapa_reside}='Etapa ejemplo 1' or ${etapa_reside}='Etapa ejemplo 2' "
 "or ${etapa_reside}='Etapa ejemplo 3' or ${etapa_reside}='Etapa ejemplo 4' "
 "or ${etapa_reside}='Etapa ejemplo' and ${manzana_reside}='Etapa 1'",
 "minimal", None, None, None, None,
 "filter_manzana=${manzana_reside} or filter_etapa=${etapa_reside}", None, None],

# Torre — Etapa torres y Etapa ejemplo Etapas 2 y 3
["select_one torre", "torre_reside",
 "* Seleccione torre donde usted reside actualmente",
 None, "true",
 "${etapa_reside}='Etapa' or ${etapa_reside}='Etapa' or ${etapa_reside}='Etapa' "
 "or ${etapa_reside}='Etapa' or ${etapa_reside}='Etapa ejemplo' "
 "or ${etapa_reside}='Etapa' or ${etapa_reside}='Territorio B' "
 "or ${manzana_reside}='Etapa 2' or ${manzana_reside}='Etapa 3'",
 "minimal", None, None, None, None,
 "filter_manzana=${manzana_reside} or filter_etapa=${etapa_reside}", None, None],

# Lote/predio — siempre que haya etapa seleccionada y no sea 'otro'
["select_one lotep", "lotep_reside",
 "* Seleccione lote donde usted reside actualmente",
 None, "true",
 "${etapa_reside}!=''",
 "minimal", None, None, None, None,
 "filter_manzana=${manzana_reside} or filter_etapa=${etapa_reside}", None, None],
```

---

### Choices — estructura de columnas

La hoja choices tiene **8 columnas** (no las 3 estándar). Copiar exactamente:

```
list_name | name | label | filter_ciudad | filtro_sem | filter_territorio | filter_etapa | filter_manzana
```

**Listas:**

| list_name | Valores clave |
|---|---|
| `ciudad` | `ciudad_a`, `ciudad_b` |
| `territorio` | `terr_a` (filter_ciudad=ciudad_a), `terr_b` (filter_ciudad=ciudad_b), `otro` (filter_ciudad=otro) |
| `etapa` | Todas las etapas Territorio A (filter_territorio=terr_a) y Territorio B (filter_territorio=terr_b) |
| `manzana` | Subdivisiones de etapas con manzana (filter_etapa=nombre_etapa) |
| `terraza` | Identificadores de terraza por etapa (filter_etapa=nombre_etapa) |
| `torre` | Numeradas por etapa (filter_etapa=nombre_etapa) |
| `lotep` | Miles de filas — numeradas únicas por territorio+etapa — copiar del Excel de referencia |

> ⛔ **Las choices de `lotep` tienen miles de filas. NUNCA generarlas manualmente.**
> Copiarlas byte a byte desde el archivo `direcciones_proyecto.xlsx` entregado por el usuario.
> Si el usuario no lo adjunta, pedirlo explícitamente antes de continuar.

---

### calculate consolidador `dir_ok`

```python
["calculate", "dir_ok", None, None, None, None, None, None, None, None,
 "if(${territorio_reside} != 'otro' and ${territorio_reside} != '' "
 "   and ${lotep_reside} != '', '1', "
 "if(${territorio_reside} = 'otro' "
 "   and string-length(${otro_territorio_esp}) > 0, '1', '0'))",
 None, None, None],
```

---

### Cómo insertar en el XLS completo

1. El grupo de dirección va dentro del `begin_group` de la sección que corresponda (típicamente datos personales/datos de residencia).
2. El `begin_group` del módulo puede tener `appearance = 'field-list'` para mostrar todo en una pantalla si el instrumento lo indica.
3. El `dir_ok` se usa en el `secN_ok` como condición de completitud de la sección.
4. Si el formulario **no** recoge `ciudad_reside` antes (porque ya se sabe cuál es), el campo `ciudad_reside` puede pre-poblarse con un `calculate` y ocultarse.

---

### Archivo de referencia

El Excel `direcciones_proyecto.xlsx` es la **fuente de verdad** para todas las choices.
Cuando el usuario lo adjunte, leer con openpyxl y copiar las hojas survey+choices al formulario en construcción — no reinterpretar ni resumir.
