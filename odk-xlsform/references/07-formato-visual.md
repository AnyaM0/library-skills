# Formato Visual del XLSForm — Guía de Implementación

El XLSForm no solo debe funcionar técnicamente. Debe ser **legible, auditable y fácil de mantener**.
Un analista nuevo debe poder abrir el archivo y entender la arquitectura sin explicación.

> **Pregunta de auditoría:** "¿Un analista o programador nuevo podría entender este XLS rápidamente?"
> Si la respuesta es no — mejorar la organización visual antes de entregar.

---

## Paleta de colores por sección principal

Cada sección principal recibe un color de fondo distinto. Ese color se aplica a:
- La fila `begin_group` de la sección
- La fila `end_group` de la sección
- Todas las preguntas internas del bloque

Paleta base suave (ajustable según número de secciones):

| Sección | Hex fill | Descripción |
|---|---|---|
| Sección 1 | `DDEEFF` | Azul suave |
| Sección 2 | `DFF2D8` | Verde suave |
| Sección 3 | `FFF3CC` | Amarillo suave |
| Sección 4 | `F4DDFF` | Lila suave |
| Sección 5 | `FFE8D6` | Melocotón suave |
| Sección 6 | `D6EAF8` | Celeste suave |
| Sección 7+ | Rotar paleta con tonos igualmente suaves | |

⛔ No saturar. Claridad y legibilidad primero.

---

## Marcación visual de elementos críticos

| Elemento | Indicador visual | Hex |
|---|---|---|
| `begin_group` / `end_group` | Color de sección + **negrita** en columna `type` | (ver paleta) |
| `begin_repeat` / `end_repeat` | Fondo naranja suave + **negrita** | `FFE0CC` |
| Filas con `relevant` no vacío | Fondo gris muy claro (sobre el color de sección) | `F0F0F0` |
| Filas `calculate` | Fondo gris medio — variable no visible en campo | `D9D9D9` |
| Campos `required = yes` | Fuente en **negrita** | — |
| Campos críticos (GPS, foto, ID principal) | Fondo amarillo intenso | `FFEB9C` |
| `note` / mensajes informativos | Sin color especial — label claro es suficiente | — |

---

## Implementación con openpyxl

### Estructura base del coloreado

```python
from openpyxl.styles import PatternFill, Font, Alignment

# Paleta de secciones
SECTION_COLORS = [
    "DDEEFF",  # S1 - azul
    "DFF2D8",  # S2 - verde
    "FFF3CC",  # S3 - amarillo
    "F4DDFF",  # S4 - lila
    "FFE8D6",  # S5 - melocotón
    "D6EAF8",  # S6 - celeste
]

# Colores especiales
COLOR_REPEAT   = "FFE0CC"  # begin/end_repeat — naranja
COLOR_RELEVANT = "F0F0F0"  # filas con relevant — gris claro
COLOR_CALC     = "D9D9D9"  # calculate — gris medio
COLOR_CRITICAL = "FFEB9C"  # GPS, foto, ID — amarillo intenso

def make_fill(hex_color):
    return PatternFill(start_color=hex_color, end_color=hex_color, fill_type="solid")

def make_bold():
    return Font(bold=True)
```

### Lógica de aplicación por fila

```python
def apply_visual_format(ws, survey_rows):
    """
    ws: hoja 'survey' del workbook
    survey_rows: lista de dicts con keys: type, name, relevant, required, row_index, section_index
    """
    header_row = 1  # fila 1 es el encabezado

    for item in survey_rows:
        row = item["row_index"] + 2  # +1 por header, +1 por índice 0-based
        row_type = item.get("type", "")
        relevant = item.get("relevant", "")
        required = item.get("required", "")
        section_idx = item.get("section_index", 0)

        section_color = SECTION_COLORS[section_idx % len(SECTION_COLORS)]

        # Determinar color base de la fila
        if "begin_repeat" in row_type or "end_repeat" in row_type:
            fill_color = COLOR_REPEAT
            bold = True
        elif "begin_group" in row_type or "end_group" in row_type:
            fill_color = section_color
            bold = True
        elif row_type == "calculate":
            fill_color = COLOR_CALC
            bold = False
        elif item.get("is_critical"):  # GPS, foto, ID principal
            fill_color = COLOR_CRITICAL
            bold = required == "yes"
        else:
            fill_color = section_color
            bold = required == "yes"

        # Aplicar fill a columnas A-N (14 columnas del survey)
        for col in range(1, 15):
            cell = ws.cell(row=row, column=col)
            cell.fill = make_fill(fill_color)
            if bold:
                cell.font = make_bold()

        # Marcar relevant: sombreado gris claro SOBRE el color de sección
        # Se aplica solo a columna F (relevant) para no perder el color de sección
        if relevant and relevant not in (None, "", "None"):
            ws.cell(row=row, column=6).fill = make_fill(COLOR_RELEVANT)
```

### Patrón de uso en el script principal

```python
# Después de definir rows_survey, antes de guardar:
survey_data = []
section_idx = -1

for i, row in enumerate(rows_survey):
    row_type = row[0] if row else ""
    is_new_section = "begin_group" in str(row_type) and row[1] != "formulario_principal"
    if is_new_section:
        section_idx += 1

    is_critical = str(row[0]) in ["geopoint", "image"] or \
                  (str(row[1]).startswith("id_") or str(row[1]).endswith("_id"))

    survey_data.append({
        "type": row[0],
        "name": row[1] if len(row) > 1 else "",
        "relevant": row[5] if len(row) > 5 else "",
        "required": row[4] if len(row) > 4 else "",
        "row_index": i,
        "section_index": max(section_idx, 0),
        "is_critical": is_critical,
    })

apply_visual_format(ws_s, survey_data)
```

---

## Criterios visuales del XLSForm profesional

El XLSForm también es una **herramienta de comunicación técnica**. Facilita:
- Revisión con el cliente o equipo
- Validación metodológica
- Detección de errores en flujos condicionales
- Discusión de cambios futuros

Un formulario bien formateado visualmente reduce el tiempo de auditoría y aumenta la confianza del equipo en el instrumento.
