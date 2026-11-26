# Runtime QA — 2026-11-26 (финальная коррекция заглушек изображений)

- Команда: `renpy /workspace/game test qa_routes --report-detailed`
  (рабочая игра `D:\gameMake\ZnT-1\ZnT1`, медиа смонтированы по
  `/mnt/host/d/gameMake/ZnT-1/ZnT1_MEDIA`).
- Лог: `.tmp/renpy_qa/logs/qa_routes_final_sprites.log`.
- Compile: `renpy /workspace/game compile` → **RC=0**.
- `qa_routes`: **PASSED — 83/83 testcase, 83 assertions, 0 failed**, 103.03 с.
  `qa_languages`/`qa_visual` — NOT RUN (другие suite).
- Что проверялось: 1752 замены в 84 `.rpy` (старые hex-стемы → корректные DEC-стемы;
  `id(K)` с DEC-оригиналом → DEC-стемы), 145 новых webp-заглушек, откат
  ложной замены `id(787)`.
- Регрессий по маршрутам/гейтам/навигации нет; новых sprite-fallback для
  DEC-стем в логе нет (остались известные `g 2 sad` → `g 2`, PROVISIONAL 572).
- Статика: `check_project.py` errors=0, warnings=306, RESULT OK;
  `check_renpy_syntax.py` OK.
- Outer `timeout` вернул 124 (Xvfb-обёртка не завершилась после вывода отчёта);
  лог содержит `Status: PASSED` — артефакт запуска, не дефект.

- Финальный проход: `id(787)` заменён на original по базе блока
  `SCENEDAT.BIN_00000786.TM2_0000` (webp создан); в сценариях осталось только
  4 вхождения `id(1142)`/`id(1151)`, для которых оригиналов нет ни под одним
  именем. Регрессий нет.
