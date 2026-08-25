# README — Guía y Buenas Prácticas

Carga este archivo cuando el usuario pida crear/mejorar un README, cuando estés
entregando un proyecto nuevo desde cero, o cuando publiques/empaquetes un
componente, librería o skill que otros van a instalar o usar.

Basado en la guía "README 101" (make-a-readme.md).

---

## Qué es y por qué importa

Un README es el archivo de texto que presenta y explica un proyecto: qué es,
para qué sirve y cómo se usa. Es la forma más rápida de responder las
preguntas que tu audiencia va a tener sobre instalación, uso y cómo colaborar
contigo — antes de que tengan que preguntar o leer el código fuente.

## Quién y cuándo

Cualquiera que trabaje en un proyecto de código, especialmente si otros van a
usarlo o contribuir. Créalo **antes** de mostrar el proyecto a otros o
publicarlo — idealmente es el primer archivo del proyecto (README-Driven
Development: escribir el README primero ayuda a pensar el diseño y el API
antes de programar).

## Dónde va

En el directorio raíz del proyecto. Ahí es donde alguien nuevo empieza a
explorar, y donde GitHub, GitLab y Bitbucket lo detectan y renderizan
automáticamente junto al listado de archivos.

## En qué formato

Markdown (`README.md`) es el estándar de facto — permite formato ligero
(títulos, listas, código, links) sin perder legibilidad como texto plano.
Otras opciones existen (texto plano, reStructuredText en proyectos Python,
Textile) pero Markdown es la elección por defecto salvo que el ecosistema del
proyecto indique otra cosa.

---

## Estructura recomendada

No todo README necesita todas las secciones — ajusta según el tipo de
proyecto (librería, app, CLI, skill, API). Como referencia:

| Sección | Contenido | ¿Cuándo omitir? |
|---|---|---|
| **Título + descripción corta** | Qué es el proyecto en 1-2 líneas | Nunca |
| **Badges** (opcional) | Build status, versión, licencia, cobertura | Proyectos internos/privados sin CI visible |
| **Demo / Screenshot** | Imagen o GIF si es visual (UI, CLI con output) | Librerías puramente lógicas sin salida visual |
| **Instalación** | Comandos exactos, requisitos previos, versión mínima | Nunca en proyectos instalables |
| **Uso / Quickstart** | El ejemplo más simple que funciona, copiable y pegable | Nunca |
| **API / Configuración** | Parámetros, variables de entorno, opciones | Solo si el proyecto expone una API/config |
| **Estructura del proyecto** | Árbol de carpetas si no es obvio | Proyectos triviales de 1-2 archivos |
| **Tests** | Cómo correr la suite de pruebas | Si no hay tests, no inventar la sección |
| **Contribución** | Cómo levantar el entorno, convenciones, PR flow | Proyectos personales sin colaboradores |
| **Licencia** | Tipo de licencia | Nunca en proyectos públicos |
| **Créditos/Contacto** | Autores, agradecimientos, cómo contactar | Opcional |

---

## Buenas prácticas por tipo de proyecto

La estructura general de arriba aplica siempre, pero cada tipo de proyecto
tiene secciones y énfasis propios. Usa esto para decidir qué priorizar y qué
incluir además de lo básico (título, instalación, uso).

### API (REST, GraphQL, webhooks…)

- **Base URL / entorno**: URL de producción y de staging/sandbox si existen.
- **Autenticación**: mecanismo exacto (API key en header, Bearer token, OAuth) con
  un ejemplo de request que incluya el header real, no `<tu-token-aquí>` genérico
  sin contexto de dónde se obtiene.
- **Endpoints**: tabla con método, ruta, descripción — no repitas el código de
  las rutas, enlaza a `references/` o a la doc de OpenAPI/Swagger si es extensa.
- **Ejemplo de request/response**: al menos uno completo (curl o fetch) con el
  JSON de respuesta real, incluyendo un caso de error típico (401, 422…).
- **Códigos de error**: tabla de códigos propios de la API si no son HTTP
  estándar (p. ej. `ERR_QUOTA_EXCEEDED`).
- **Versionado y rate limits**: si aplica, indícalo explícitamente (`/v1/`,
  límite de requests/minuto) — es lo primero que rompe integraciones si falta.

### CLI

- **Instalación global vs local**: deja claro si es `npm install -g`, `pipx
  install`, un binario descargable, etc. — son flujos distintos.
- **Tabla de comandos y flags**: comando, qué hace, flags principales con su
  default. No documentes flags de debug/internos salvo que sean de uso común.
- **Ejemplo con output real**: muestra el comando *y* lo que imprime en
  terminal, no solo el comando — el output es lo que confirma que funcionó.
- **Exit codes**: si el CLI se usa en scripts/CI, documenta qué significa cada
  código de salida distinto de 0.
- **Configuración**: si lee un archivo de config (`.clirc`, `config.yaml`),
  muestra un ejemplo mínimo funcional, no solo el schema completo.

### Librería (paquete para importar)

- **API pública primero**: qué funciones/clases/componentes se exportan y para
  qué sirve cada uno en una línea — antes de explicar la implementación interna.
- **Ejemplo de import + uso mínimo**: el snippet más corto que produce un
  resultado visible, copiable y pegable tal cual (mismo estándar de "código
  verificado" que el resto de la skill).
- **Compatibilidad**: versión mínima del lenguaje/runtime y de peer
  dependencies (React 18+, Node 20+…) — evita issues de "no funciona" por
  versión no soportada.
- **Tipos**: si es TypeScript o expone `.d.ts`, menciónalo explícitamente;
  ahorra al consumidor tener que revisar el código para saberlo.
- **Tree-shaking / tamaño del bundle**: si es relevante para librerías
  frontend, indica si los imports son named (tree-shakeable) o si el paquete
  completo se incluye siempre.

### Skill (formato Claude / agentes)

- **Qué activa la skill**: frases o contextos disparadores concretos, tomados
  del `description` del frontmatter — no repitas el frontmatter completo, tradúcelo
  a ejemplos de prompts reales del usuario.
- **Qué produce**: tipo de output (archivo, respuesta en texto, código) y
  formato exacto, para que quien la instale sepa qué esperar antes de probarla.
- **Estructura de archivos de la skill**: si tiene `references/`, `scripts/` o
  `assets/`, un árbol corto explicando qué hay en cada uno.
- **Requisitos**: herramientas o acceso que necesita (bash, acceso a red,
  librerías externas) si no son evidentes.
- No documentes aquí la lógica interna completa del `SKILL.md` — el README de
  una skill es para quien la va a *instalar y usar*, no para quien la va a
  *editar*; ese detalle vive en el propio `SKILL.md`.

---

## Principios de un buen README

- **Responde primero lo que el lector busca primero**: qué es → cómo lo
  instalo → cómo lo uso. No entierres el quickstart bajo historia o filosofía
  del proyecto.
- **El primer ejemplo de uso debe funcionar copiado y pegado tal cual.** Sin
  pasos implícitos, sin "obviamente necesitas configurar X" sin decir cómo.
  Este mismo estándar de "código verificado, no código que probablemente
  funciona" aplica igual aquí que en el resto del código (ver comportamientos
  prohibidos en `SKILL.md`).
- **Sé específico, no genérico.** "Instala las dependencias" no sirve;
  `npm install` sí. Evita frases de relleno que no aportan información
  ejecutable.
- **Mantén el README sincronizado con el código.** Un README desactualizado es
  peor que no tener README — genera confianza falsa. Si cambias el API
  público, actualiza el README en el mismo entregable.
- **No dupliques documentación extensa dentro del README.** Si el proyecto
  necesita documentación larga (guías, referencia de API completa), el README
  enlaza a esa documentación en vez de reproducirla — mismo principio DRY que
  aplica al código.

---

## Cuándo generar un README como parte de la entrega

Genera o actualiza `README.md` sin que el usuario lo pida explícitamente
cuando:
- Se crea un proyecto nuevo desde cero (carpeta con `package.json`,
  `pyproject.toml`, estructura de módulos, etc.)
- Se crea una librería, componente reutilizable, CLI o API pensada para que
  otros la instalen o consuman
- El usuario pide "empaquetar" o "dejar listo para publicar/compartir" algo

En cambio, **no** generes README para: scripts de un solo uso, fixes puntuales
a un archivo existente, o cuando el proyecto ya tiene un README y el cambio no
afecta instalación/uso/API pública (en ese caso, solo actualiza la sección
afectada).

---

## Checklist — Auto-verificación de README

Ejecuta este checklist internamente antes de entregar cualquier `README.md`
nuevo o modificado. Si algún punto falla, corrígelo antes de entregar.

### Contenido esencial

- [ ] ¿El título + descripción corta dicen qué es el proyecto en 1-2 líneas?
- [ ] ¿La sección de instalación tiene comandos exactos, no "instala las dependencias"?
- [ ] ¿Hay un ejemplo de uso/quickstart antes de cualquier explicación extensa?

### El ejemplo funciona de verdad

- [ ] ¿El primer ejemplo de uso funciona copiado y pegado tal cual, sin pasos implícitos?
- [ ] Si el ejemplo depende de config/env vars, ¿están mostradas con valores de ejemplo, no solo nombradas?
- [ ] Si es una API o CLI, ¿el ejemplo muestra también el output/response real, no solo el comando/request?

### Específico por tipo de proyecto

- [ ] ¿Incluí las secciones propias del tipo de proyecto (ver "Buenas prácticas por tipo de proyecto" arriba) y no solo la estructura genérica?
- [ ] ¿Omití secciones que no aplican (badges en un proyecto interno, tests si no hay tests) en vez de dejarlas vacías o inventadas?

### Sincronización y ruido

- [ ] ¿El README refleja el código/API tal como quedó en esta entrega, no una versión anterior?
- [ ] Si el proyecto ya tenía README, ¿actualicé solo la sección afectada en vez de reescribir todo sin necesidad?
- [ ] ¿Evité duplicar documentación extensa que ya vive en `references/` o en otra doc, enlazándola en vez de reproducirla?

### Especificidad

- [ ] ¿Cada instrucción es accionable (`npm install`, no "configura el proyecto")?
- [ ] ¿Los placeholders (`<tu-token>`, `<usuario>`) indican de dónde se obtiene el valor real?

---

**Si todos los puntos están ✓ → entrega el README.**

**Si alguno está ✗ → corrígelo primero.**
