# 02 — Tipos de Campo, Hints y Appearance

---

## Hints — Decisión inteligente antes de escribir

⛔ **No generar hints automáticamente como "Ej: …" en todos los campos.**

Antes de crear un hint, identificar qué tipo necesita el campo:

| Tipo | Cuándo usarlo | Formato |
|---|---|---|
| **Instrucción** | El usuario necesita orientación, el dato tiene reglas, el error común es de proceso o formato | "Escriba sus nombres completos" |
| **Ejemplo** | El formato puede ser ambiguo, existen muchas formas de escribir el dato, el usuario necesita referencia visual | "Ej: 3001234567" |
| **Sin hint** | La pregunta es autoexplicativa, el label ya dice todo, un hint solo añadiría ruido | `None` |

**Pregunta de decisión:** *¿Qué necesita el usuario para diligenciar bien este campo?*
No: "¿hay que ponerle hint?" — sino: "¿qué tipo de hint ayuda, o ninguno?"

⛔ El hint nunca debe repetir el label. No debe rellenar — debe ayudar.

---

## Tabla de hints por tipo de campo

| Campo | Hint correcto | Tipo | Razonamiento |
|---|---|---|---|
| `nombres` | `"Escriba sus nombres completos"` | Instrucción | Completitud, sin sesgar con un nombre de ejemplo |
| `apellidos` | `"Escriba sus apellidos completos"` | Instrucción | Idem |
| `correo` / `email` | `None` | Sin hint | Label autoexplicativo; el constraint valida el formato |
| `celular` / `teléfono` | `"Ingrese los 10 dígitos sin espacios ni guiones"` | Instrucción | El formato de 10 dígitos no es obvio para todos los encuestados |
| Cédula de ciudadanía | `"Entre 6 y 10 dígitos, sin puntos ni comas"` | Instrucción | Límite colombiano obligatorio |
| Tarjeta de identidad | `"10 u 11 dígitos, sin puntos ni comas"` | Instrucción | Límite colombiano obligatorio |
| NIT | `"9 dígitos exactos, sin dígito de verificación"` | Instrucción | Límite colombiano obligatorio |
| CE / PEP / PPT | `"Sin puntos ni guiones, máximo N caracteres"` | Instrucción | Límite de formato obligatorio |
| `fecha_nac` con bloqueo de edad | `"Debe ser mayor de 18 años"` | Instrucción | Solo si el instrumento lo indica |
| Dirección | `"Ej: Carrera 10 #15-20"` | Ejemplo | Muchas formas de escribirla; el ejemplo reduce errores |
| `decimal` de magnitud alta | `"Ej: 1.500.000"` | Ejemplo | Guía de escala y separadores |
| `decimal` con punto | `"Ej: 2.5"` | Ejemplo | Aclara separador decimal |
| `integer` de cantidad | Depende — ver regla abajo | Instrucción o ejemplo | |
| `select_multiple` | `"Seleccione una o más opciones"` | Instrucción | Aclara la mecánica sin sesgar opciones |
| `select_one` con radio buttons visibles | `None` | Sin hint | Las opciones son visibles; el hint sobra |
| `text` de libre escritura variable | Depende — ver regla abajo | Instrucción o ejemplo | |
| `text` de observaciones | `"Describa con detalle lo que observó"` | Instrucción | Orienta la profundidad esperada |
| `geopoint` | `"Ubíquese en el lugar exacto antes de capturar"` | Instrucción | Reduce error de captura GPS |
| `image` | `"Tome la foto con buena luz y de frente"` | Instrucción | Reduce fotos inutilizables |

### Regla para `integer` de cantidad

- Si la escala es evidente para el encuestador → `None`
- Si la magnitud puede variar mucho y generar error → ejemplo: `"Ej: 5"`
- Si hay restricción de rango → instrucción: `"Ingrese un valor entre 1 y 100"`

### Regla para `text` de libre escritura

- Si el campo es autoexplicativo → `None`
- Si el formato puede ser ambiguo → ejemplo: `"Ej: García López"`
- Si hay riesgo de respuesta incompleta → instrucción: `"Describa con al menos una oración"`

---

## `appearance = minimal` — regla de uso

`minimal` convierte `select_one` en un menú desplegable.
Reservar radio buttons (sin `minimal`) para preguntas donde el encuestado necesita comparar opciones antes de decidir.

| Condición | `appearance` | Razón |
|---|---|---|
| Lista ≥ 8 opciones (ingresos, municipios, ocupaciones) | `minimal` | Demasiados radio buttons saturan la pantalla |
| Lista ≤ 7 opciones sencillas (sí/no, estrato, género) | *(vacío)* | El encuestado ve todo de un vistazo |
| Pocas opciones pero la decisión requiere comparar | *(vacío)* | Los radio buttons invitan a leer todas antes de decidir |
| Opciones técnicas/largas que no requieren reflexión (tipo de documento) | `minimal` | Son clasificaciones, no decisiones |

**Regla práctica:** *¿Necesita el encuestado leer TODAS las opciones para decidir bien?*
- Sí → sin `minimal` (radio buttons)
- No → `minimal` (desplegable)

```python
# ✅ Lista larga → minimal
["select_one rango_ingresos_l","ingresos_mensuales",
 "¿Cuánto ingresó mensualmente? (COP)",
 None,"yes",None,"minimal",None,None,None,None,None,None,None],

# ✅ Decisión reflexiva → sin minimal
["select_one modelo_negocio_l","modelo_negocio",
 "Modelo de negocio",
 "Es la forma en que su emprendimiento gana dinero",
 "yes",None,None,None,None,None,None,None,None,None],

# ✅ Opciones técnicas aunque sean pocas → minimal
["select_one tipo_doc_l","tipo_doc",
 "Tipo de documento de identidad",
 None,"yes",None,"minimal",None,None,None,None,None,None,None],
```

---

## `select_multiple` con opción exclusiva — ⛔ OBLIGATORIO

Cuando una pregunta incluye opción de ausencia total (`ninguno`, `no_tiene`, `no_aplica`, `no_sabe`, `desconoce`, `no_responde`), agregar siempre constraint exclusivo:

```python
["select_multiple dias_l","dias_disponibilidad",
 "¿Qué días tiene disponibilidad?",
 "Seleccione una o más opciones. Si no tiene disponibilidad, seleccione 'No tiene'.",
 "yes",None,None,None,
 "not(selected(., 'no_tiene') and count-selected(.) > 1)",
 "Si selecciona 'No tiene', no puede seleccionar otros días.",
 None,None,None,None],
```

Cambiar `'no_tiene'` por el `name` real de la opción exclusiva en cada caso.

---

## Texto largo — `appearance = multiline`

Para observaciones, motivaciones o descripciones extensas:

```python
["text","observaciones","Observaciones adicionales",
 "Describa con detalle lo que observó",
 "no",None,"multiline",None,None,None,None,None,None,None],
```
