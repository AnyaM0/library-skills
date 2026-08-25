# Claude Skills — sistemas de conocimiento para agentes de IA

Tres skills en producción construidas bajo la arquitectura **Thin Harness, Fat Skills**:
la inteligencia no vive en el prompt del agente, vive en capas de conocimiento versionado
que el agente carga solo cuando las necesita.

Cada skill nació de un problema real y repetido. La regla que las une: cuando un agente
falla de la misma forma dos veces, el arreglo no es un mejor prompt — es infraestructura
permanente.

---

## Las skills

| Skill | Qué resuelve | Peso |
|---|---|---|
| **`odk-xlsform`** | Construye formularios ODK/XLSForm listos para producción a partir de un PDF o una descripción. Incluye navegación por secciones con XPath, validaciones, formato visual y un verificador determinístico. | 10 archivos de referencia + script de verificación |
| **`skillify`** | Diseña sistemas de agentes por capas. Define qué va en el harness, qué va en una skill y cómo convertir una falla recurrente en infraestructura. | Framework + patrones de resolver |
| **`clean-code-generation`** | Genera código de calidad de producción en cualquier stack: protocolo de clarificación, convención de estructura de carpetas, checklist de calidad obligatorio antes de entregar. | Principios SOLID/DRY/KISS + checklist |

---

## Cómo se usan

Las skills siguen el formato estándar de Claude Code: una carpeta con `SKILL.md`
(frontmatter + instrucciones) y archivos de apoyo que se cargan bajo demanda.

```bash
git clone https://github.com/TU-USUARIO/claude-skills.git
cp -r claude-skills/odk-xlsform ~/.claude/skills/
```

Reinicia Claude Code y la skill se activa sola cuando la conversación la necesita:

```
> Convierte este PDF en un formulario ODK con consentimiento y validación de cédula
```

El agente carga `SKILL.md`, decide qué referencias necesita, construye el `.xlsx` y lo
pasa por `verify_form.py` antes de entregarlo.

---

## La arquitectura

**El harness es delgado.** Contiene solo enrutamiento: cuándo activar qué. No contiene
conocimiento de dominio.

**Las skills son gruesas.** Contienen el conocimiento real y se cargan por capas:

```
SKILL.md              ← siempre en contexto: cuándo activar, fases, mapa de archivos
└── references/       ← se cargan solo cuando la fase lo exige
└── scripts/          ← verificación determinística, no probabilística
└── assets/           ← plantillas base
```

**La verificación no se delega al modelo.** `odk-xlsform` termina ejecutando un script en
Python que valida balance de grupos, integridad de choices, columnas obligatorias y
consistencia de filtros. Un LLM puede convencerse a sí mismo de que el formulario está
bien; un script no.

**Carga progresiva.** Un `SKILL.md` de 380 líneas puede orquestar más de 2.000 líneas de
conocimiento sin saturar el contexto, porque cada referencia se abre solo en la fase que
la necesita.

---

## Sobre el contenido

Estas skills se desarrollaron resolviendo problemas de operación real. Las versiones
publicadas aquí están **generalizadas**: los textos legales, nomenclaturas territoriales
y datos operativos específicos fueron reemplazados por marcadores (`[NOMBRE DE LA
ORGANIZACIÓN]`, `Territorio A`, `Etapa 1`) para que sean adaptables a cualquier
organización. La metodología, los patrones técnicos y el código son íntegros.

Los archivos de datos propietarios no se incluyen. Donde una skill los requiere, el
`SKILL.md` indica que los aporta el usuario.

---

## Licencia

MIT — ver [LICENSE](LICENSE).

---

**Ana Pérez Aguilar** · Ingeniería de Sistemas · Datos e IA aplicada
