# QA-отчёты (runtime / functional)

Индекс результатов инвентаризации портированных глав и маршрутов.
Все отчёты созданы 2026-11-20 в рамках задачи `renpy-qa`.

## Запуск тестов

```bash
# Основные маршруты (49 testcase)
RENPY_PATH_TO_SAVES=/workspace/.tmp/renpy_qa/saves_final \
RENPY_SKIP_SPLASHSCREEN=1 \
  renpy /workspace/game test qa_routes --report-detailed

# Языки RU/JA (2 testcase; отдельный savedir — язык пишется в persistent)
RENPY_PATH_TO_SAVES=/workspace/.tmp/renpy_qa/saves_langs_final \
RENPY_SKIP_SPLASHSCREEN=1 \
  renpy /workspace/game test qa_languages --report-detailed

# Визуальный baseline (1 testcase)
RENPY_PATH_TO_SAVES=/workspace/.tmp/renpy_qa/saves_visual_final \
RENPY_SKIP_SPLASHSCREEN=1 \
  renpy /workspace/game test qa_visual --report-detailed
```

`RENPY_SKIP_SPLASHSCREEN=1` — штатная опция SDK (пропуск 93-с интро-ролика),
не меняет поведение обычной игры.

## Отчёты

| Файл | Содержание |
|---|---|
| `commit_manifest.md` | Манифест файлов и сообщение коммита |
| `2026-11-20_unknown_id_jump_points.md` | Готовые `jump <label>` для перехода к сценам с неизвестными id |
| `2026-11-20_unknown_image_ids.md` | Список 156 id фонов/CG/спрайтов без доказанного имени |
| `2026-11-20_open_issues.md` | Аудит остаточных проблем и приоритеты |
| `2026-11-20_e2e_walkthrough.md` | Настоящий сквозной проход без Jump: 250/250, найдено 4 дефекта |
| `2026-11-20_full_run.md` | Полный прогон: 76/76 testcase, все suite + статика + GUI smoke |
| `2026-11-20_routes_inventory.md` | Сводка: карта глав, рут-диспетчер, результаты, findings, ограничения |
| `2026-11-20_route_map.md` | Полная карта: 1437 лейблов, 304 меню, 1873 jump |
| `2026-11-20_conditions_crosscheck.md` | Сверка 49 условий потока с `routes.md` §2 — расхождений нет |
| `2026-11-20_sympathy_crosscheck.md` | Сверка 272 вызовов `update_sympathy` с каноном — 0 расхождений |
| `2026-11-20_ch0_runtime.md` … `2026-11-20_ch10_runtime.md` | Пооглавные отчёты (0–10) |
| `2026-11-20_ch_extra_runtime.md` | Extra-главы (sp_l1/sp90/sp91/sp_d1) |

## Легенда статусов

- **PASS** — тест реально запускался, ожидаемые assertions выполнены.
- **BASELINE CREATED — VISUAL REVIEWED (PASS)** — снимок создан и просмотрен вручную; пиксельное сравнение не выполнялось.
- **BLOCKED: TEST HARNESS** — проверка не automation-совместима (Save/Load в testcase); не является дефектом игры.
- **WARNING** — ожидаемые `id(K)`-заглушки и голоса в очереди транскрипций (не ERROR).

## Итог

- `qa_routes`: **49/49 PASSED**, 19 assertions
- `qa_languages`: **2/2 PASSED**
- `qa_visual`: **1/1 PASSED**
- Static checks по 12 целям × 5 утилит: OK / OK с предупреждениями
- `renpy game compile`: rc=0; `check_project.py`: RESULT: OK

Логи: `.tmp/renpy_qa/logs/`. Временные снимки и savedir — вне git.
EOF