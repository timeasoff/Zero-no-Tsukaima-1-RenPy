# Runtime QA — 2026-11-26 (финальный аудит 100% порта)

- Команда: `renpy /workspace/game test qa_routes --report-detailed`
  (контейнер `vsc-znt1…`, рабочая игра `D:\gameMake\ZnT-1\ZnT1`, медиа смонтированы
  по `/mnt/host/d/gameMake/ZnT-1/ZnT1_MEDIA`).
- Лог: `.tmp/renpy_qa/logs/qa_routes11.log`.
- Результат: **PASSED — 83/83 testcase, 83 assertions, 0 failed, 0 xfailed**,
  время 104.95 с. `qa_languages` / `qa_visual` — NOT RUN (другие suite).
- Что проверялось после правок: 55 JA-строк без сырых директив, 20 вставленных
  `dissolve_fx("id(K)")` в `sp90.rpy`/`sp91.rpy`, 8 JA-исправлений,
  5 добавленных мыслей-приглашений в `script-ch1_10.rpy` и оба `tl/`.
- Регрессий по маршрутам/гейтам/навигации нет.
- Статические проверки: `check_renpy_syntax.py` OK; `check_project.py` errors=0,
  warnings=307, strings=18644 (+5), **RESULT: OK**.
- Примечание: outer-обёртка `timeout` вернула 124 (Ren'Py не завершил Xvfb-процесс
  после вывода отчёта), но сам лог содержит `Status: PASSED` и полный summary —
  это артефакт запуска, не дефект игры.
