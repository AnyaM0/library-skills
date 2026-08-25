# Resolver Patterns — Referencia

Patrones comunes para estructurar resolvers (AGENTS.md) y evitar los errores más frecuentes.

---

## Anatomía de un Resolver Bien Diseñado

Un resolver bien diseñado tiene tres capas:

### 1. Tabla de Routing Principal
Mapea intents a skills. Las frases en "Intent" son lo que el modelo matchea.

```markdown
| Intent / Trigger | Skill | Dominio temporal |
|-----------------|-------|-----------------|
| "mi reunión de ayer", "evento histórico" | calendar-recall | > 48h en pasado |
| "qué tengo hoy", "próxima reunión" | calendar-check | Futuro próximo |
| "crea un evento", "agenda esto" | calendar-create | Escritura |
| "qué hora es", "en cuánto tiempo" | context-now | Tiempo actual |
```

### 2. Reglas de Filing al Brain
Qué va a dónde. Sin esto, cada skill hardcodea su propio directorio.

### 3. Reglas de Prioridad
Cuando dos skills podrían matchear, cuál gana.

---

## Anti-patrones Comunes

### ❌ Skills hardcoding sus propios paths
```python
# MAL: el skill decide solo dónde guardar
output_path = "brain/sources/"  # hardcodeado

# BIEN: el skill consulta el resolver
output_path = resolver.get_path(content_type="article")
```

### ❌ Triggers ambiguos que causan falsos positivos
```
# MAL: overlap entre calendar-recall y calendar-check
calendar-recall: "calendario, reunión, evento"
calendar-check:  "calendario, qué tengo, evento"
# → "qué evento tengo" podría ir a cualquiera

# BIEN: triggers no ambiguos
calendar-recall: "buscar evento pasado, cuándo fue, historial de"
calendar-check:  "próxima reunión, qué tengo HOY, agenda de mañana"
```

### ❌ Resolver que crece sin auditoría
Síntoma: tienes 40 skills y nunca corriste check-resolvable.
Fix: correr `python scripts/check_resolvable.py` semanalmente.

---

## Matriz de Skills por Dominio

Usa este patrón para documentar skills relacionados y prevenir duplicados:

```markdown
## Dominio: Calendar

| Skill | Dominio temporal | Operación | Script |
|-------|-----------------|-----------|--------|
| calendar-recall | > 48h pasado | Lectura | calendar-recall.py |
| calendar-check | Futuro / hoy | Lectura | calendar-check.py |
| calendar-create | Cualquiera | Escritura | calendar-create.py |
| context-now | Ahora mismo | Lectura | context-now.py |

Regla: ningún skill de este dominio hace llamadas a APIs externas
para eventos históricos. Todo lo histórico va a scripts locales.
```

---

## Señales de que tu Resolver Necesita Refactoring

1. **Tu CLAUDE.md / instrucciones principales > 500 líneas** → Convierte en resolver con pointers
2. **Tienes skills que nadie usa** → Probablemente son skills oscuros (no están en el resolver)
3. **El agente a veces usa el skill equivocado** → Tienes triggers ambiguos, corre resolver evals
4. **Dos skills hacen lo mismo** → Falla en auditoría DRY, elimina uno o diferencia claramente
5. **Un skill siempre falla en el mismo tipo de input** → Falta un caso en el resolver trigger
