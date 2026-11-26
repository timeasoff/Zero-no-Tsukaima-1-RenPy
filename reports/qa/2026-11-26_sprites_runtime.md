# Runtime QA — 2026-11-26 (спрайтовые заглушки)

- Команда: `renpy /workspace/game test qa_routes --report-detailed`
  (рабочая игра `D:\gameMake\ZnT-1\ZnT1`, медиа смонтированы по
  `/mnt/host/d/gameMake/ZnT-1/ZnT1_MEDIA`).
- Лог: `.tmp/renpy_qa/logs/qa_routes_sprites.log`.
- Compile: `renpy /workspace/game compile` → **RC=0**.
- `qa_routes`: **PASSED — 83/83 testcase, 83 assertions, 0 failed**, 103.48 с.
  `qa_languages`/`qa_visual` — NOT RUN (другие suite).
- Проверено после замены 3 вызовов `show_sprites(("id(787)"))` на
  `SCENEDAT.BIN_00000313.TM2_0000` и создания webp-заглушки: регрессий нет,
  новых `[QA][SPRITE-FALLBACK]` для stem нет; остались известные fallback'ы
  `g 2 sad` → `g 2` (PROVISIONAL 572, без оригинала).
- Статика: `check_project.py` errors=0, warnings=307, RESULT OK;
  `check_renpy_syntax.py` OK.
- Outer `timeout` вернул 124 (Xvfb-обёртка не завершилась после вывода отчёта);
  лог содержит `Status: PASSED` — артефакт запуска, не дефект.
