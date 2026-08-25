# 03 — Listas Estándar

## Consentimiento informado — ⛔ NUNCA MODIFICAR

Todo formulario debe comenzar con el bloque de consentimiento, antes de cualquier
pregunta. El texto está en negrilla con `**...**`. No adaptar, no resumir, no traducir.

### Texto estándar

```python
CONSENTIMIENTO_NOTA = (
    "**AUTORIZACIÓN DE TRATAMIENTO DE DATOS**\n\n"
    "Autorizo a [NOMBRE DE LA ORGANIZACIÓN] para que la información y datos personales "
    "suministrados puedan ser procesados, recolectados, almacenados, usados, circulados, "
    "suprimidos, compartidos, actualizados, transmitidos, de acuerdo con los términos y "
    "condiciones de las políticas de Privacidad.\n\n"
    "Lea la política antes de responder: "
    "[URL DE LA POLÍTICA DE DATOS]"
)
```

### Estructura obligatoria del bloque

```python
# 1. Nota con el texto de autorización
["note","nota_consentimiento", CONSENTIMIENTO_NOTA,
 None,None,None,None,None,None,None,None,None,None,None],

# 2. Pregunta de autorización
["select_one si_no_consentimiento_l","consentimiento",
 "¿Autoriza el tratamiento de sus datos personales?",
 None,"yes",None,None,None,None,None,None,None,None,None],

# 3. Nota de cierre para quien dice 'no'
["note","nota_no_consentimiento",
 "Gracias por su tiempo. No podemos continuar sin su autorización.",
 None,None,"${consentimiento} = 'no'",None,None,None,None,None,None,None,None],

# 4. Grupo principal — TODO el formulario va aquí dentro
["begin_group","formulario_principal","Formulario",
 None,None,"${consentimiento} = 'si'",None,None,None,None,None,None,None,None],

# ... todas las secciones del formulario ...

["end_group",None,None,None,None,None,None,None,None,None,None,None,None,None],
```

### Choices del bloque de consentimiento

```python
# Siempre agregar estas 4 choices — son base de todo formulario
["si_no_consentimiento_l","si",
 "Declaro que he leído y autorizo a [NOMBRE DE LA ORGANIZACIÓN] para el tratamiento de mis datos personales"],
["si_no_consentimiento_l","no","No autorizo"],
["si_no","si","Sí"],
["si_no","no","No"],
```

---

## Lista de género — ⛔ OBLIGATORIO EN TODO FORMULARIO PERSONAL

```python
["genero_l","masculino",        "Masculino"],
["genero_l","femenino",         "Femenino"],
["genero_l","no_se_identifica", "No se identifica"],
```

> ⛔ **NUNCA** agregar: "Otro", "Prefiero no decir", "No binario", "LGBTQ+" ni ninguna variante.
> La lista estándar tiene exactamente 3 opciones. Sin excepciones.

Pregunta estándar:

```python
["select_one genero_l","genero","Género",
 None,"yes",relevant_seccion,None,None,None,None,None,None,None,None],
```

---

## Lista estrato

```python
["estrato_l","1","1"],
["estrato_l","2","2"],
["estrato_l","3","3"],
["estrato_l","4","4"],
["estrato_l","5","5"],
["estrato_l","6","6"],
```

Con constraint:

```python
["integer","estrato","Estrato socioeconómico",
 "Ej: 3","yes",None,None,None,
 ". >= 1 and . <= 6","El estrato debe estar entre 1 y 6",
 None,None,None,None],
```

---

## Lista tipo de documento

```python
["tipo_doc_l","cedula_ciudadania",  "Cédula de ciudadanía"],
["tipo_doc_l","tarjeta_identidad",  "Tarjeta de identidad"],
["tipo_doc_l","cedula_extranjeria", "Cédula de extranjería"],
["tipo_doc_l","pep",                "PEP (Permiso Especial de Permanencia)"],
["tipo_doc_l","ppt",                "PPT (Permiso por Protección Temporal)"],
```

---

## Lista nivel educativo

```python
["nivel_edu_l","ninguno",      "Ninguno"],
["nivel_edu_l","primaria",     "Primaria"],
["nivel_edu_l","secundaria",   "Bachillerato / Secundaria"],
["nivel_edu_l","tecnico",      "Técnico"],
["nivel_edu_l","tecnologo",    "Tecnólogo"],
["nivel_edu_l","universitario","Universitario"],
["nivel_edu_l","posgrado",     "Posgrado"],
```

> Usar `appearance = minimal` — es una clasificación técnica, no reflexiva.

---

## Listas Sí / No

```python
# Para preguntas simples — usar si_no (ya definida en consentimiento)
["si_no","si","Sí"],
["si_no","no","No"],
```
