# Runtime QA — 2026-11-26 (type="cg" у CG-вызовов)

- Команда: `renpy /workspace/game test qa_routes --report-detailed`
  (рабочая игра `D:\gameMake\ZnT-1\ZnT1`, медиа смонтированы по
  `/mnt/host/d/gameMake/ZnT-1/ZnT1_MEDIA`).
- Лог: `.tmp/renpy_qa/logs/qa_routes_cgtype.log`.
- Compile: `renpy /workspace/game compile` → **RC=0**.
- `qa_routes`: **PASSED — 83/83 testcase, 83 assertions, 0 failed**, 102.92 с.
- Проверялось после добавления `type="cg"` в 777 вызовов в 51 файле:
  регрессий по маршрутам/гейтам/навигации нет.
- Статика: `check_project.py` errors=0, warnings=306, RESULT OK;
  `check_renpy_syntax.py` OK. Повторный скан CG: 0 настоящих пропусков.
- Outer `timeout` вернул 124 (Xvfb-обёртка) — артефакт запуска, лог содержит
  `Status: PASSED`.
