# 04 — Identificación Colombiana

## Tabla de constraints por campo

| Campo | Tipo ODK | `constraint` | `hint::Español` |
|---|---|---|---|
| Celular / teléfono | `text` | `regex(., '^[0-9]{10}$')` | **Sin hint** |
| NIT | `integer` | `. >= 100000000 and . <= 999999999` | `"El NIT debe tener exactamente 9 dígitos, sin dígito de verificación"` |
| Cédula de ciudadanía (CC) | `integer` | `. >= 100000 and . <= 9999999999` | `"La cédula debe tener entre 6 y 10 dígitos, sin puntos ni comas"` |
| Tarjeta de identidad (TI) | `integer` | `. >= 1000000000 and . <= 99999999999` | `"La tarjeta debe tener 10 u 11 dígitos, sin puntos ni comas"` |
| Cédula de extranjería (CE) | `text` | `regex(., '^[A-Za-z0-9\-]{4,12}$')` | `"Sin puntos ni guiones, máximo 12 caracteres"` |
| PEP | `text` | `regex(., '^[A-Za-z0-9\-]{4,20}$')` | `"Sin puntos ni guiones, máximo 20 caracteres"` |
| PPT | `text` | `regex(., '^[A-Za-z0-9\-]{4,20}$')` | `"Sin puntos ni guiones, máximo 20 caracteres"` |
| Edad (años) | `integer` | `. >= 0 and . <= 120` | `"Ej: 25"` |
| Estrato | `integer` | `. >= 1 and . <= 6` | `"Ej: 3"` |

> ⚠️ **Celular**: la instrucción de formato está implícita en el label. **NO agregar hint.**
> El `constraint` con regex garantiza exactamente 10 dígitos.

---

## Patrón completo de documentos de identidad

Los documentos se capturan con **campos separados por tipo**.
`integer` para documentos estrictamente numéricos (CC, TI).
`text` para los que pueden contener letras o guiones (CE, PEP, PPT).

```python
# 1. Tipo de documento — select_one con minimal (clasificación técnica)
["select_one tipo_doc_l","tipo_doc","Tipo de documento de identidad",
 None,"yes",relevant_seccion,"minimal",None,None,None,None,None,None,None],

# 2. Campos por tipo — cada uno visible solo cuando su tipo está seleccionado

["integer","num_doc_cc","Número de documento — Cédula de ciudadanía",
 "La cédula debe tener entre 6 y 10 dígitos, sin puntos ni comas",
 "yes","${tipo_doc} = 'cedula_ciudadania'",None,None,
 ". >= 100000 and . <= 9999999999",
 "La cédula de ciudadanía debe tener entre 6 y 10 dígitos",
 None,None,None,None],

["integer","num_doc_ti","Número de documento — Tarjeta de identidad",
 "La tarjeta debe tener 10 u 11 dígitos, sin puntos ni comas",
 "yes","${tipo_doc} = 'tarjeta_identidad'",None,None,
 ". >= 1000000000 and . <= 99999999999",
 "La tarjeta de identidad debe tener 10 u 11 dígitos",
 None,None,None,None],

["text","num_doc_ce","Número de documento — Cédula de extranjería",
 "Sin puntos ni guiones, máximo 12 caracteres",
 "yes","${tipo_doc} = 'cedula_extranjeria'",None,None,
 "regex(., '^[A-Za-z0-9\\-]{4,12}$')",
 "La cédula de extranjería debe tener entre 4 y 12 caracteres alfanuméricos",
 None,None,None,None],

["text","num_doc_pep","Número de documento — PEP",
 "Sin puntos ni guiones, máximo 20 caracteres",
 "yes","${tipo_doc} = 'pep'",None,None,
 "regex(., '^[A-Za-z0-9\\-]{4,20}$')",
 "El PEP debe tener entre 4 y 20 caracteres alfanuméricos",
 None,None,None,None],

["text","num_doc_ppt","Número de documento — PPT",
 "Sin puntos ni guiones, máximo 20 caracteres",
 "yes","${tipo_doc} = 'ppt'",None,None,
 "regex(., '^[A-Za-z0-9\\-]{4,20}$')",
 "El PPT debe tener entre 4 y 20 caracteres alfanuméricos",
 None,None,None,None],

# 3. calculate consolidador — retorna '1' cuando el documento está completo
#    Usado en el gatillo de la siguiente sección: ${num_doc_ok} = '1'
["calculate","num_doc_ok",None,None,None,None,None,None,None,None,
 "if(${tipo_doc} = 'cedula_ciudadania' and ${num_doc_cc} != '', '1', "
 "if(${tipo_doc} = 'tarjeta_identidad' and ${num_doc_ti} != '', '1', "
 "if(${tipo_doc} = 'cedula_extranjeria' and string-length(${num_doc_ce}) > 0, '1', "
 "if(${tipo_doc} = 'pep' and string-length(${num_doc_pep}) > 0, '1', "
 "if(${tipo_doc} = 'ppt' and string-length(${num_doc_ppt}) > 0, '1', '0')))))",
 None,None,None],
```

---

## Celular — patrón

```python
["text","celular","Número de celular (10 dígitos)",
 None,"yes",None,None,None,
 "regex(., '^[0-9]{10}$')",
 "El celular debe tener exactamente 10 dígitos",
 None,None,None,None],
```

> El label ya dice "10 dígitos" — no agregar hint adicional.

---

## NIT — patrón

```python
["integer","nit","NIT de la empresa",
 "El NIT debe tener exactamente 9 dígitos, sin dígito de verificación",
 "yes",None,None,None,
 ". >= 100000000 and . <= 999999999",
 "El NIT debe tener exactamente 9 dígitos",
 None,None,None,None],
```
