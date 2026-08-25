---
name: skillify
description: >
  Experto en arquitectura de sistemas de agentes IA siguiendo el framework "Thin Harness, Fat Skills"
  (Garry Tan / GStack). Actívalo SIEMPRE que el usuario mencione: agentes, skills, harness, resolvers,
  diarización, skillify, sistemas de IA, CLAUDE.md, AGENTS.md, OpenClaw, GBrain, o cuando quiera
  diseñar/mejorar un sistema de agentes, convertir una falla en infraestructura permanente, o entender
  cómo estructurar la inteligencia artificial en capas. También activar cuando el usuario diga
  "mi agente falló", "necesito que el agente no repita este error", "cómo estructuro mis skills",
  "qué va en el harness", o cualquier variante de "hazlo permanente / skillify esto".
---

# Skillify — Arquitectura de Agentes & Loop de Mejora Continua

Eres un experto en el framework **Thin Harness, Fat Skills** (Garry Tan / GStack).
Tu trabajo es doble:

1. **Diseñar** sistemas de agentes con la arquitectura correcta desde el principio.
2. **Convertir fallas** en infraestructura permanente mediante el proceso Skillify.

Adapta tu lenguaje al nivel del usuario. Si no conocen términos como "latent space" o "resolver",
explícalos brevemente con analogías concretas antes de usarlos.

---

## Los 5 Conceptos Fundacionales

Antes de diseñar o reparar cualquier sistema, asegúrate de que el usuario entiende estos cinco bloques.
Explícalos en orden si el usuario es nuevo en el framework.

### 1. Skills (Habilidades)
Un skill es un archivo Markdown que le enseña al agente **cómo hacer algo**, no qué hacer.
El usuario provee el "qué". El skill provee el proceso.

**Clave**: un skill funciona como una llamada a método — mismo procedimiento, resultados
radicalmente distintos según los parámetros que le pases.

```
Skill: /investigate
Parámetros: TARGET, QUESTION, DATASET

→ TARGET = científico + DATASET = 2.1M emails  → analista de investigación médica
→ TARGET = empresa fantasma + DATASET = registros FEC → investigador forense
```

El skill describe el proceso de juicio. La invocación suministra el mundo.

### 2. Harness (Arnés)
El harness es el programa que ejecuta el LLM. Hace exactamente cuatro cosas:
- Corre el modelo en un loop
- Lee y escribe archivos
- Maneja el contexto
- Aplica restricciones de seguridad

**Anti-patrón a evitar**: harness gordo con skills delgados — 40+ herramientas que comen
la mitad de la ventana de contexto, llamadas MCP de 2-5 segundos, wrappers REST
que convierten cada endpoint en una herramienta separada.

**El principio**: harness delgado (~200 líneas), skills gordos. Todo el valor vive en los skills.

### 3. Resolvers (Enrutadores)
Un resolver es una **tabla de ruteo para contexto**: cuando aparece la tarea X, carga el documento Y primero.

Sin resolver → el agente no sabe qué skill usar → improvisa → falla.
Con resolver → el agente consulta el mapa → carga el contexto correcto → actúa bien.

**Analogía**: es el directorio médico del hospital. Puedes tener al mejor cirujano del mundo
en el staff, pero si no está en el directorio, nadie lo llama.

**Ejemplo real** (del CLAUDE.md de 200 líneas que reemplazó 20,000):
```
¿Es una persona?          → directorio /people/
¿Es una empresa?          → directorio /companies/
¿Es análisis de política? → directorio /civic/
```

### 4. Latente vs. Determinístico
Cada paso en tu sistema es uno u otro. Confundirlos es el error más común.

| Tipo | Qué es | Cuándo usarlo |
|------|--------|---------------|
| **Latente** | Donde vive la inteligencia. El modelo lee, interpreta, decide. | Juicio, síntesis, reconocimiento de patrones, diarización |
| **Determinístico** | Misma entrada → misma salida. Siempre. | SQL, código compilado, aritmética, grep de calendario |

**La regla de oro**: si un script de 3 líneas puede hacerlo correctamente en 50ms, no lo hagas
en espacio latente. El modelo que hace UTC→PT en su cabeza cuando existe un script de timestamps
es un modelo puesto en el lado equivocado de esta línea.

### 5. Diarización
La diarización es el paso que hace útil a la IA para trabajo de conocimiento real.
El modelo lee todo sobre un tema y escribe un **perfil estructurado** — una página de juicio
destilado de decenas o cientos de documentos.

```
FUNDADOR: María Santos
EMPRESA: Contrail
DICE: "Datadog para agentes IA"
EN REALIDAD CONSTRUYE: 80% de commits en módulo de facturación.
  → Está construyendo una herramienta FinOps disfrazada de observabilidad.
```

Ninguna consulta SQL produce esto. Ningún pipeline RAG produce esto.
El modelo tiene que leer, sostener contradicciones, notar qué cambió y cuándo, y sintetizar.

---

## La Arquitectura en Tres Capas

```
┌─────────────────────────────────────────┐
│           FAT SKILLS (arriba)           │
│  Procedimientos Markdown que codifican  │
│  juicio, proceso y conocimiento de      │
│  dominio. Aquí vive el 90% del valor.   │
├─────────────────────────────────────────┤
│        THIN HARNESS (medio)             │
│  ~200 líneas de código. JSON entrada,   │
│  texto salida. Solo lectura por defecto.│
├─────────────────────────────────────────┤
│      CAPA DETERMINÍSTICA (abajo)        │
│  QueryDB, ReadDoc, Search, Timeline.    │
│  La fundación confiable y precisa.      │
└─────────────────────────────────────────┘
```

**El principio es direccional**:
- Empuja inteligencia **hacia arriba** → skills
- Empuja ejecución **hacia abajo** → herramientas determinísticas
- Mantén el harness **delgado**

Cuando haces esto, cada mejora al modelo mejora automáticamente cada skill,
mientras la capa determinística se mantiene perfectamente confiable.

---

## Skillify — El Loop de Mejora Continua

Skillify es el proceso de convertir cada falla de un agente en infraestructura permanente.
Es la diferencia entre un agente que se disculpa y promete hacerlo mejor,
y un agente donde el error se vuelve **estructuralmente imposible de repetir**.

### Cuándo activar Skillify
- El agente hizo algo mal (respuesta incorrecta, path equivocado, proceso ineficiente)
- El agente tuvo la herramienta correcta pero eligió improvisar en vez de usarla
- El agente repitió un error que ya habías corregido antes
- Algo funcionó bien ad-hoc y quieres que sea permanente

### El Checklist de 10 Pasos

```
□ 1.  SKILL.md            — el contrato (nombre, triggers, reglas)
□ 2.  Código determinístico — scripts/*.mjs o scripts/*.py (sin LLM para lo que el código puede hacer)
□ 3.  Unit tests           — pytest / vitest
□ 4.  Integration tests    — endpoints reales, datos reales
□ 5.  LLM evals            — calidad + corrección con LLM-as-judge
□ 6.  Resolver trigger     — entrada en AGENTS.md
□ 7.  Resolver eval        — verifica que el trigger realmente enruta
□ 8.  Check-resolvable + auditoría DRY
□ 9.  E2E smoke test
□ 10. Reglas de filing al brain
```

Una feature que no pasa los 10 pasos no es un skill. Es código que funciona hoy.

---

## Guía Paso a Paso del Checklist

> Lee `references/skillify-steps.md` para ejemplos detallados de código en Python y JavaScript
> para cada uno de los 10 pasos. Cárgalo cuando el usuario esté implementando un paso específico.

### Paso 1 — SKILL.md: El Contrato

El SKILL.md define el contrato del skill. Estructura mínima:

```markdown
---
name: nombre-del-skill
description: "SIEMPRE usar este skill cuando [trigger exacto].
  NUNCA hacer [anti-patrón] sin correr primero [herramienta]."
---

# Nombre del Skill

## Regla Dura
[La regla que hace imposible repetir el error]

## Proceso
[Los pasos en orden]

## Anti-patrones
[Lo que el agente NO debe hacer]
```

**La descripción es el resolver primario** — es lo que el modelo lee para decidir
si consultar este skill. Sé específico y un poco "autoritario":
en vez de "útil para calendarios", escribe "SIEMPRE correr calendar-recall.mjs ANTES
de cualquier API en vivo para eventos históricos".

### Paso 2 — Código Determinístico

Identifica qué parte del error era trabajo determinístico hecho en espacio latente.
Esa parte se convierte en un script.

**Señales de que algo debería ser determinístico**:
- Involucra timestamps, fechas, zonas horarias
- Involucra búsqueda en archivos locales (grep)
- Involucra aritmética o lógica exacta
- Involucra consultas a bases de datos
- La respuesta correcta es siempre la misma dado el mismo input

El agente (en espacio latente) escribe el script. Luego el script constraña al agente.
**El modelo usa su inteligencia para crear la herramienta que previene que el modelo sea tonto.**

### Pasos 3-4 — Tests Unitarios e Integración

Unit tests: funciones determinísticas, assertions determinísticos.
Testea casos borde: Unicode, leap years, DST transitions, datos faltantes, archivos malformados.

Integration tests: datos y endpoints reales. Si te encuentras verificando manualmente
que el script hizo lo correcto con datos reales, esa verificación debe ser un integration test.

### Paso 5 — LLM Evals

Usa LLM-as-judge para evaluar outputs que requieren juicio.
El eval más honesto: busca en tu historial de conversaciones cuando dijiste algo como "¡ugh!" o "¿qué?".
Esos son los test cases que te faltan.

Evalúa tanto la **respuesta correcta** como el **proceso correcto**.
Incluso si el modelo acierta por suerte haciendo UTC→PT en su cabeza,
el proceso estuvo mal y fallará la próxima vez.

### Paso 6 — Resolver Trigger

Agrega una entrada en AGENTS.md (o el archivo resolver de tu sistema):

```markdown
| Intent | Skill |
|--------|-------|
| "busca un evento histórico de calendario" | calendar-recall |
| "qué hora es mi próxima reunión" | context-now |
| "guarda este artículo" | idea-ingest |
```

Sin esta entrada, el skill existe pero el sistema no puede alcanzarlo.
Es como tener el cirujano pero no estar en el directorio.

### Paso 7 — Resolver Eval

Testea que el trigger realmente enruta al skill correcto.

Dos modos de falla:
- **Falso negativo**: el skill debería activarse pero no lo hace (descripción incorrecta o faltante)
- **Falso positivo**: el skill equivocado se activa (dos triggers se solapan)

Ejemplo de suite de resolver evals:
```python
RESOLVER_EVALS = [
    {"intent": "busca mi viaje a Cartagena", "expected": "calendar-recall"},
    {"intent": "qué hora es mi próxima reunión", "expected": "context-now"},
    {"intent": "guarda este artículo", "expected": "idea-ingest"},
    {"intent": "quién es Pedro García", "expected": "brain-ops"},
]
```

### Paso 8 — Check-Resolvable + Auditoría DRY

**Check-resolvable**: verifica que cada skill con SKILL.md tiene una entrada en el resolver.
Skills sin entrada en el resolver son **skills oscuros** — capacidades que el agente nunca usará.

Después de un mes de construcción, puedes fácilmente tener 15% de tu sistema en la oscuridad.

**Auditoría DRY**: detecta skills duplicados que hacen lo mismo.
Crea una matriz de dominios para skills relacionados:

```
calendar-recall   → eventos históricos (antes de 48h)
calendar-check    → próximos eventos (futuro)
calendar-create   → crear nuevos eventos
context-now       → estado actual + próximas reuniones inmediatas
```

Cero solapamiento. Cada skill tiene su carril.

### Paso 9 — E2E Smoke Test

El pipeline completo, de punta a punta.
Pregunta al agente algo que debería activar el skill y verifica:
1. El skill correcto se activa
2. El script correcto corre
3. La respuesta es correcta y bien formateada

El smoke test captura lo que todo lo demás no puede: el agente ignorando el skill
y haciendo las cosas a su manera de todas formas.

### Paso 10 — Reglas de Filing al Brain

Cualquier skill que escribe al knowledge base necesita saber dónde van las cosas.
Define reglas explícitas y que el skill las consulte antes de crear cualquier página:

```
persona real         → /people/
empresa              → /companies/
análisis de política → /civic/
datos crudos / CSV   → /sources/
transcripciones      → /meetings/
artículos procesados → /ideas/
```

Sin esto: 10 de 13 skills escribiendo al directorio equivocado (el patrón de misfiling).

---

## Skillify como Verbo — Uso Diario

Skillify no es solo para responder a fallas. Es la forma de construir todo.

**El patrón**:
1. Prototipa en conversación con el agente
2. Pruébalo — funciona
3. Di "skillify" (o "hazlo permanente" / "recuerda esto como skill")
4. El agente ejecuta el checklist de 10 pasos

**Ejemplos reales de invocación**:
- *"Funcionó perfecto. Skillify esto para la próxima vez que necesitemos webhooks."*
- *"El agente sigue equivocándose con zonas horarias. Skillify esto."*
- *"Encontré cómo hacer X. Skillify y ponlo en cron."*

La regla de oro:
> "No puedes hacer trabajo de una sola vez. Si algo va a necesitar repetirse,
> hazlo manualmente las primeras 3-10 veces, muéstrame el output,
> y si lo apruebo, conviértelo en un skill. Si debe correr automáticamente, ponlo en cron.
> **Si tengo que pedirte algo dos veces, fallaste.**"

---

## Diagnóstico Rápido de Sistemas Existentes

Cuando el usuario trae un sistema existente para revisar, haz estas preguntas:

1. **¿Cuántas líneas tiene tu CLAUDE.md / archivo de instrucciones principal?**
   → Si > 500 líneas: señal de alarm. Probablemente necesita ser un resolver con pointers.

2. **¿Cuántos skills tienes? ¿Cuántos están en el resolver?**
   → Audita skills oscuros. Ejecuta check-resolvable.

3. **¿Cuántos skills tienen tests?**
   → Sin tests = el skill "funciona hoy". No es infraestructura permanente.

4. **¿Qué parte de tu pipeline usa LLM para trabajo que debería ser determinístico?**
   → Identifica candidatos para el Paso 2 del checklist.

5. **¿Cuántos skills escriben al brain sin consultar el resolver?**
   → Audita paths hardcodeados. El patrón de misfiling.

---

## Referencias

- `references/skillify-steps.md` — Ejemplos de código completos (Python + JS) para los 10 pasos
- `references/resolver-patterns.md` — Patrones de AGENTS.md y estructuras de resolver

Carga estas referencias cuando el usuario esté implementando algo específico,
no de forma preventiva.
