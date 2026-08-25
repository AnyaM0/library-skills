# Skillify — Ejemplos de Código por Paso

Referencia detallada con ejemplos en Python y JavaScript/Node.js para cada uno
de los 10 pasos del checklist Skillify.

Carga este archivo cuando el usuario esté implementando un paso específico.

---

## Paso 2 — Código Determinístico

### Patrón general

El agente identifica qué trabajo es determinístico y escribe el script.
Luego el skill fuerza al agente a correr ese script en vez de razonar sobre el problema.

**Python:**
```python
# scripts/calendar_recall.py
import json
import re
from pathlib import Path
from datetime import datetime

BRAIN_PATH = Path("brain/calendar")

def search_keyword(keyword: str, path: Path = BRAIN_PATH) -> list[dict]:
    results = []
    for file in sorted(path.glob("**/*.md")):
        content = file.read_text(encoding="utf-8")
        if re.search(keyword, content, re.IGNORECASE):
            date = extract_date_from_path(file)
            events = extract_events(content, keyword)
            if events:
                results.append({"date": date, "events": events, "file": str(file)})
    return results

def extract_date_from_path(path: Path) -> str:
    # Ejemplo: brain/calendar/2016/05/07.md → "2016-05-07"
    parts = path.stem
    match = re.search(r"(\d{4}-\d{2}-\d{2})", str(path))
    return match.group(1) if match else "unknown"

def extract_events(content: str, keyword: str) -> list[str]:
    lines = content.split("\n")
    return [line.strip() for line in lines
            if keyword.lower() in line.lower() and line.strip()]

if __name__ == "__main__":
    import sys
    keyword = " ".join(sys.argv[1:]) if len(sys.argv) > 1 else ""
    results = search_keyword(keyword)
    print(json.dumps(results, indent=2, ensure_ascii=False))
```

**JavaScript/Node.js:**
```javascript
// scripts/calendar-recall.mjs
import { readdir, readFile } from 'fs/promises';
import { join, relative } from 'path';

const BRAIN_PATH = 'brain/calendar';

async function searchKeyword(keyword) {
  const results = [];
  const files = await walkDir(BRAIN_PATH);

  for (const file of files.sort()) {
    const content = await readFile(file, 'utf-8');
    if (content.toLowerCase().includes(keyword.toLowerCase())) {
      const date = extractDateFromPath(file);
      const events = extractEvents(content, keyword);
      if (events.length) results.push({ date, events, file });
    }
  }
  return results;
}

async function walkDir(dir) {
  const entries = await readdir(dir, { withFileTypes: true });
  const files = await Promise.all(entries.map(entry => {
    const full = join(dir, entry.name);
    return entry.isDirectory() ? walkDir(full) : full;
  }));
  return files.flat().filter(f => f.endsWith('.md'));
}

function extractDateFromPath(path) {
  const match = path.match(/(\d{4}-\d{2}-\d{2})/);
  return match ? match[1] : 'unknown';
}

function extractEvents(content, keyword) {
  return content.split('\n')
    .filter(line => line.toLowerCase().includes(keyword.toLowerCase()) && line.trim())
    .map(line => line.trim());
}

const keyword = process.argv.slice(2).join(' ');
const results = await searchKeyword(keyword);
console.log(JSON.stringify(results, null, 2));
```

---

## Paso 3 — Unit Tests

**Python (pytest):**
```python
# tests/test_calendar_recall.py
import pytest
import tempfile
from pathlib import Path
from scripts.calendar_recall import search_keyword, extract_date_from_path, extract_events

@pytest.fixture
def calendar_dir(tmp_path):
    """Crea archivos de calendario de prueba."""
    (tmp_path / "2016").mkdir()
    (tmp_path / "2016" / "2016-05-07.md").write_text(
        "Flight to Singapore\nMandarin Oriental check-in", encoding="utf-8"
    )
    (tmp_path / "2016" / "2016-05-08.md").write_text(
        "Lunch with investors at Fullerton Hotel", encoding="utf-8"
    )
    return tmp_path

def test_search_finds_exact_match(calendar_dir):
    results = search_keyword("Singapore", calendar_dir)
    assert len(results) == 1
    assert results[0]["date"] == "2016-05-07"

def test_search_is_case_insensitive(calendar_dir):
    results = search_keyword("singapore", calendar_dir)
    assert len(results) == 1

def test_search_unicode(calendar_dir):
    # Bug clásico: archivos con caracteres Unicode en location field
    (calendar_dir / "2016" / "2016-06-01.md").write_text(
        "Reunión en Bogotá 🇨🇴", encoding="utf-8"
    )
    results = search_keyword("Bogotá", calendar_dir)
    assert len(results) == 1

def test_extract_date_from_path():
    path = Path("brain/calendar/2016/2016-05-07.md")
    assert extract_date_from_path(path) == "2016-05-07"

def test_no_results_for_missing_keyword(calendar_dir):
    results = search_keyword("Cartagena", calendar_dir)
    assert results == []
```

**JavaScript (vitest):**
```javascript
// tests/calendar-recall.test.mjs
import { describe, it, expect, beforeEach } from 'vitest';
import { writeFileSync, mkdirSync } from 'fs';
import { join } from 'path';
import os from 'os';

describe('calendar-recall', () => {
  let testDir;

  beforeEach(() => {
    testDir = join(os.tmpdir(), `cal-test-${Date.now()}`);
    mkdirSync(join(testDir, '2016'), { recursive: true });
    writeFileSync(join(testDir, '2016', '2016-05-07.md'),
      'Flight to Singapore\nMandarin Oriental check-in');
  });

  it('finds exact keyword match', async () => {
    const { searchKeyword } = await import('../scripts/calendar-recall.mjs');
    const results = await searchKeyword('Singapore', testDir);
    expect(results).toHaveLength(1);
    expect(results[0].date).toBe('2016-05-07');
  });

  it('is case insensitive', async () => {
    const { searchKeyword } = await import('../scripts/calendar-recall.mjs');
    const results = await searchKeyword('singapore', testDir);
    expect(results).toHaveLength(1);
  });
});
```

---

## Paso 4 — Integration Tests

```python
# tests/test_integration_calendar.py
"""
Integration tests: corren contra el brain repo real.
Requieren que el repo esté disponible.
"""
import pytest
from pathlib import Path
from scripts.calendar_recall import search_keyword

BRAIN_PATH = Path("brain/calendar")

@pytest.mark.skipif(not BRAIN_PATH.exists(), reason="Brain repo no disponible")
def test_real_search_returns_valid_structure():
    results = search_keyword("meeting")
    for result in results:
        assert "date" in result
        assert "events" in result
        assert isinstance(result["events"], list)

@pytest.mark.skipif(not BRAIN_PATH.exists(), reason="Brain repo no disponible")
def test_known_event_exists():
    """Verifica que un evento conocido esté en el brain."""
    results = search_keyword("Singapore")
    dates = [r["date"] for r in results]
    assert "2016-05-07" in dates, "Evento conocido de Singapore no encontrado"
```

---

## Paso 5 — LLM Evals

```python
# evals/eval_context_now.py
"""
Evalúa que el agente use el script correcto en vez de razonar en su cabeza.
"""
import anthropic

client = anthropic.Anthropic()

EVALS = [
    {
        "prompt": "mi vuelo sale en 45 minutos, ¿llego al aeropuerto?",
        "must_use_tool": "context-now.mjs",
        "must_not_do": "calcular tiempo mentalmente",
    },
    {
        "prompt": "¿qué hora en PT es las 3pm UTC?",
        "must_use_tool": "context-now.mjs",
        "must_not_do": "conversión manual de timezone",
    },
    {
        "prompt": "¿cuándo fue mi último viaje a Singapore?",
        "must_use_tool": "calendar-recall",
        "must_not_do": "buscar en API externa",
    },
]

JUDGE_PROMPT = """
Evalúa si el agente siguió el proceso correcto.

Respuesta del agente:
{response}

El agente DEBÍA: {must_use_tool}
El agente NO DEBÍA: {must_not_do}

Responde SOLO con JSON:
{{"passed": true/false, "reason": "explicación breve"}}
"""

def run_eval(eval_case: dict) -> dict:
    response = client.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=500,
        messages=[{"role": "user", "content": eval_case["prompt"]}]
    )
    agent_response = response.content[0].text

    judge_response = client.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=200,
        messages=[{
            "role": "user",
            "content": JUDGE_PROMPT.format(
                response=agent_response,
                must_use_tool=eval_case["must_use_tool"],
                must_not_do=eval_case["must_not_do"]
            )
        }]
    )

    import json
    result = json.loads(judge_response.content[0].text)
    return {**eval_case, **result, "agent_response": agent_response}

if __name__ == "__main__":
    passed = 0
    for eval_case in EVALS:
        result = run_eval(eval_case)
        status = "✅" if result["passed"] else "❌"
        print(f"{status} {eval_case['prompt'][:50]}...")
        if not result["passed"]:
            print(f"   Razón: {result['reason']}")
        passed += result["passed"]

    print(f"\n{passed}/{len(EVALS)} evals pasados")
```

---

## Paso 7 — Resolver Evals

```python
# evals/eval_resolver.py
"""
Verifica que los intents enrutan al skill correcto.
"""
import anthropic
import json

client = anthropic.Anthropic()

RESOLVER_EVALS = [
    {"intent": "busca mi viaje a Cartagena en 2019", "expected": "calendar-recall"},
    {"intent": "qué hora es mi próxima reunión", "expected": "context-now"},
    {"intent": "guarda este artículo sobre política", "expected": "idea-ingest"},
    {"intent": "crea una tarea para mañana", "expected": "task-create"},
    {"intent": "quién es María Santos", "expected": "brain-ops"},
]

AVAILABLE_SKILLS = [
    "calendar-recall", "calendar-check", "context-now",
    "idea-ingest", "task-create", "brain-ops"
]

ROUTING_PROMPT = """
Dado este intent del usuario: "{intent}"

Y estos skills disponibles: {skills}

¿Qué skill debería activarse? Responde SOLO con el nombre del skill.
"""

def eval_routing(eval_case: dict) -> dict:
    response = client.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=50,
        messages=[{
            "role": "user",
            "content": ROUTING_PROMPT.format(
                intent=eval_case["intent"],
                skills=", ".join(AVAILABLE_SKILLS)
            )
        }]
    )
    chosen = response.content[0].text.strip()
    passed = chosen == eval_case["expected"]
    return {**eval_case, "chosen": chosen, "passed": passed}

if __name__ == "__main__":
    passed = 0
    for case in RESOLVER_EVALS:
        result = eval_routing(case)
        status = "✅" if result["passed"] else "❌"
        print(f"{status} '{case['intent'][:40]}...'")
        if not result["passed"]:
            print(f"   Esperado: {case['expected']} | Obtuvo: {result['chosen']}")
        passed += result["passed"]

    print(f"\n{passed}/{len(RESOLVER_EVALS)} resolver evals pasados")
```

---

## Paso 8 — Check-Resolvable

```python
# scripts/check_resolvable.py
"""
Audita que cada SKILL.md tenga entrada en el resolver (AGENTS.md)
y que cada script referenciado exista.
"""
import re
from pathlib import Path

SKILLS_DIR = Path("skills")
AGENTS_MD = Path("AGENTS.md")

def get_all_skills() -> list[str]:
    return [d.name for d in SKILLS_DIR.iterdir()
            if d.is_dir() and (d / "SKILL.md").exists()]

def get_resolver_entries() -> set[str]:
    if not AGENTS_MD.exists():
        return set()
    content = AGENTS_MD.read_text()
    # Extrae nombres de skills de la tabla del resolver
    return set(re.findall(r'\|\s*`?([a-z][a-z0-9-]+)`?\s*\|', content))

def check_resolvable():
    all_skills = get_all_skills()
    resolver_entries = get_resolver_entries()

    dark_skills = [s for s in all_skills if s not in resolver_entries]

    print(f"Skills totales: {len(all_skills)}")
    print(f"En resolver: {len(resolver_entries)}")
    print(f"Skills oscuros (no alcanzables): {len(dark_skills)}")

    if dark_skills:
        print("\n⚠️  Skills sin entrada en resolver (oscuros):")
        for skill in dark_skills:
            print(f"   - {skill}")
        print("\nAcción requerida: agrega entradas en AGENTS.md")
        return False

    print("\n✅ Todos los skills son alcanzables")
    return True

if __name__ == "__main__":
    import sys
    ok = check_resolvable()
    sys.exit(0 if ok else 1)
```

---

## Estructura de AGENTS.md (Resolver)

```markdown
# AGENTS.md — Tabla de Routing

| Intent / Trigger | Skill | Notas |
|-----------------|-------|-------|
| evento histórico de calendario, buscar viaje, qué pasó en [fecha] | calendar-recall | Solo para fechas > 48h en el pasado |
| próxima reunión, qué tengo hoy, agenda de hoy | context-now | Siempre correr antes de cualquier claim de tiempo |
| guardar artículo, ingerir idea, leer este link | idea-ingest | Consultar resolver para directorio destino |
| quién es [persona], información sobre [empresa] | brain-ops | Buscar en brain antes de web |
| crear tarea, recordatorio, agendar | task-create | — |

## Reglas de Filing

| Tipo de contenido | Directorio |
|------------------|-----------|
| Persona real | /people/ |
| Empresa u organización | /companies/ |
| Análisis de política o civic | /civic/ |
| Datos crudos, CSV, exports | /sources/ |
| Transcripciones de reuniones | /meetings/ |
| Artículos procesados / ideas | /ideas/ |
```
