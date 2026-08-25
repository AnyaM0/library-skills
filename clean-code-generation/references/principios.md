# Principios de Código — Referencia Detallada

Carga este archivo cuando el usuario pida profundizar en algún principio,
o cuando haya duda sobre cómo aplicarlo en un caso concreto.

---

## SOLID

| Principio | Definición | Aplicación práctica |
|---|---|---|
| **Single Responsibility** | Cada función/clase/módulo hace una sola cosa bien | Si describes qué hace un módulo y usas "y", probablemente viola SRP |
| **Open/Closed** | Abierto para extensión, cerrado para modificación | Usa composición, herencia o plugins — no ifs que crecen infinitamente |
| **Liskov Substitution** | Las abstracciones son intercambiables con seguridad | Una subclase nunca debe romper el contrato de su padre |
| **Interface Segregation** | Contratos pequeños y específicos | Muchas interfaces pequeñas > una megainterface monolítica |
| **Dependency Inversion** | Depende de abstracciones, no de implementaciones | Inyecta dependencias, no las instancies adentro |

**En lenguajes funcionales:** aplica via funciones puras, composición, tipos algebraicos e inyección de dependencias funcional.

---

## DRY — Don't Repeat Yourself

Cero lógica duplicada. Si algo se repite más de una vez, se abstrae.
Aplica a: código, esquemas, configuraciones y documentación.

**Cuidado:** No sobre-abstraigas. Si la abstracción hace el código más confuso que la repetición, no la hagas.
La regla real es: misma *lógica*, no misma *apariencia*.

---

## KISS — Keep It Simple

La solución más simple que funcione correctamente es siempre preferible.
Sin abstracciones prematuras ni patrones innecesarios.

> Si se puede hacer en 10 líneas claras, no lo hagas en 30 "elegantes".

Señales de que estás violando KISS:
- Necesitas explicar el código en un comentario largo para entenderlo
- Hay capas de indirección sin beneficio claro
- El patrón elegido resuelve problemas que aún no existen

---

## YAGNI — You Aren't Gonna Need It

No agregues funcionalidad que no se ha pedido.
No planees para casos hipotéticos sin evidencia real.
Cada línea es código que alguien tiene que mantener.

> El mejor código es el que no escribiste.

---

## Zero código basura

Sin ninguna de estas cosas en el entregable final:
- Variables sin usar
- Imports sin usar
- Comentarios que repiten lo que el código ya dice
- Logs de debug (`console.log`, `print`, `debugger`)
- Bloques de código comentados ("código zombie")
- TODOs sin fecha ni responsable asignado
