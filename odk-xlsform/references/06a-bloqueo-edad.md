# 06a — Módulo Opcional: Bloqueo por Mayoría de Edad

Este módulo se activa **solo cuando el instrumento lo indica explícitamente**.
No aplicar por defecto. Señales: *"Debe ser mayor de 18 años"*, *"Solo para adultos"*.
Sin esa indicación, capturar `fecha_nac` como campo `date` normal sin ningún bloqueo.

---



### Cuándo activar

Solo cuando el instrumento incluye explícitamente la restricción de edad.
Señales: *"DD/MM/AAAA - Debe ser mayor de 18 años"*, *"Solo para adultos"*, etc.
Sin esa indicación, capturar `fecha_nac` como campo `date` normal sin ningún bloqueo.

### Implementación

```python
# 1. fecha_nac va en su POSICIÓN NATURAL dentro de la sección
#    (donde el instrumento la ubica, no al inicio ni al final)
["date","fecha_nac",
 "¿Cuál es su fecha de nacimiento? (Debe ser mayor de 18 años)",
 "(Debe ser mayor de 18 años)",    # hint — solo con este módulo activo
 "yes",None,None,None,None,None,None,None,None,None],

# 2. calculate inmediatamente después — invisible al encuestado
#    6570 días = 18 años exactos (365.25 * 18)
["calculate","es_mayor_edad",None,None,None,None,None,None,None,None,
 "if(${fecha_nac} != '' and (today() - ${fecha_nac}) >= 6570, '1', '0')",
 None,None,None],

# 3. Nota de cierre para menores — visible si es menor y ya ingresó fecha
["note","nota_menor_edad",
 "⚠️ Este formulario es solo para personas mayores de 18 años. "
 "Muchas gracias por su tiempo.",
 None,None,
 "${es_mayor_edad} = '0' and ${fecha_nac} != ''",
 None,None,None,None,None,None,None,None],

# 4. TODAS las preguntas siguientes en la misma sección llevan:
#    relevant = "${es_mayor_edad} = '1'"
#    O combinado con otra condición:
#    relevant = "${otra_condicion} and ${es_mayor_edad} = '1'"

["select_one genero_l","genero","Género",
 None,"yes","${es_mayor_edad} = '1'",
 None,None,None,None,None,None,None,None],
```

### Impacto en gatillos de secciones siguientes

Cuando este módulo está activo, agregar `and ${es_mayor_edad} = '1'` al gatillo
de **TODAS** las secciones desde S2 en adelante:

```python
gatillo_s2 = (
    "string-length(${nombres}) > 0 and "
    "${genero} != '' and "
    "${num_doc_ok} = '1' and "
    "${es_mayor_edad} = '1'"    # ← agregar siempre si el módulo está activo
)
```

---

