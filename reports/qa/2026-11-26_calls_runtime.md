# Runtime QA — 2026-11-26 (вызовы fx/show_sprites)

- Команда: `renpy /workspace/game test qa_routes --report-detailed`
  (рабочая игра `D:\gameMake\ZnT-1\ZnT1`, медиа смонтированы).
- Лог: `.tmp/renpy_qa/logs/qa_routes_calls.log`.
- Compile: `renpy /workspace/game compile` → **RC=0**.
- `qa_routes`: **PASSED — 83/83 testcase, 83 assertions, 0 failed**, 115.85 с.
- После исправления `script-ch9_1.rpy:721` (4 спрайта → 3): регрессий нет.
- Статика: `check_project.py` errors=0, warnings=306, RESULT OK;
  `check_renpy_syntax.py` OK.
- Outer `timeout` вернул 124 (Xvfb-обёртка), лог содержит `Status: PASSED`.
