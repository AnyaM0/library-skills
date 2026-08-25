# Quality Checklist — Auto-verificación de calidad

Ejecuta este checklist internamente antes de cada entrega. Si cualquier punto falla, corrígelo antes de entregar. Sin excepciones.

---

## Claridad

- [ ] ¿Entendí completamente qué se pedía?
- [ ] Si había ambigüedades, ¿pregunté antes de asumir?

## Duplicación

- [ ] ¿Existe alguna función o lógica que ya existía en el codebase?
- [ ] Si es así, ¿la reutilicé o refactoricé en lugar de duplicar?

## Código basura

- [ ] ¿Hay imports, variables o funciones sin usar?
- [ ] ¿Hay logs de debug o bloques de código comentados?

## Tamaño de archivos

- [ ] ¿Algún archivo supera 500 líneas?
- [ ] Si es así, ¿lo dividí en módulos con responsabilidades claras?

## Responsabilidad única

- [ ] ¿Cada función hace exactamente una sola cosa?
- [ ] ¿Cada módulo tiene una sola razón para cambiar?

## Nombrado

- [ ] ¿Cada nombre revela su intención sin necesitar contexto adicional?
- [ ] ¿Sigo las convenciones del lenguaje y del proyecto?

## Manejo de errores

- [ ] ¿Todos los errores posibles están manejados explícitamente?
- [ ] ¿Los mensajes de error son descriptivos y accionables?

## Seguridad

- [ ] ¿Hay secretos hardcodeados?
- [ ] ¿Los inputs del usuario están validados y sanitizados?
- [ ] ¿Las queries a base de datos son parametrizadas?

## Librerías

- [ ] ¿Todas las librerías usadas están activamente mantenidas?
- [ ] ¿Elegí la más adecuada para el problema?
- [ ] ¿La justifiqué explícitamente en la entrega?

## Necesidad (YAGNI)

- [ ] ¿Cada línea de código es necesaria para lo que se pidió?
- [ ] ¿Agregué algo que no se pidió?

## Tests

- [ ] ¿La lógica de negocio tiene tests?
- [ ] ¿Cubren casos felices, borde y error?

## Documentación

- [ ] ¿Las funciones y métodos públicos tienen documentación adecuada?
- [ ] ¿Los comentarios explican el porqué, no el qué?

---

**Si todos los puntos están ✓ → entrega el código.**

**Si alguno está ✗ → corrígelo primero.**

Al final de cada entrega incluye: `✓ Auto-check completado. Todos los criterios de calidad verificados.`
