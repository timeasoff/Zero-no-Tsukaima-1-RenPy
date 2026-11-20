# QA: модульная система покрытия всех вариантов выбора (choice matrix)

Дата: 2026-11-20.

## Масштаб

Статический скан `game/chapters/**/*.rpy`:
- **326 точек `menu:`**,
- **989 вариантов выбора** (по главам: g1=60, g2=69, g3=85, g4=39, g5=104,
  g6=34, g7=21, g8=9, g10=18, g11=21, g12=18, g13=31, g14=25, g15=18,
  g16=6, g17=15, g18=21, g19=9, g21=33, g22=27, g23=24, g24=3, g25=30,
  g26=24, g27=15, g28=6, extra=222, attention=2).

Полный перебор **комбинаций** (989 вариантов, до 3 меню подряд) экспоненциальный —
не делается. Система покрывает **каждый вариант каждой точки хотя бы один раз**
(each-choice-once): 989 testcase.

## Модульность

```
python tools/qa_generate_choice_matrix.py scan   # пересканировать реестр -> .tmp/renpy_qa/choice_registry_full.json
python tools/qa_generate_choice_matrix.py full   # game/qa_choice_matrix.rpy   (989 testcase, advance — надёжно)
python tools/qa_generate_choice_matrix.py fast   # game/qa_choice_matrix_fast.rpy (989 testcase, skip fast — быстро, но нестабильно при ::case)
```

- Реестр (`choice_registry_full.json`) — machine-readable: `file`, `line`, `chapter`,
  `label`, `ordinal`, `options[]`.
- Генератор создаёт по одному testcase на вариант: `run Jump(label)` → пройти
  предыдущие меню (выбор первого пункта) → `click "<текст варианта>"` → assert,
  что `choice` закрылся.
- `game/qa_choice_matrix.rpy` и `game/qa_choice_matrix_fast.rpy` — **сгенерированные**,
  редактируются только генератором (шапка `DO NOT EDIT BY HAND`).

## Запуск

```bash
# Полный (рекомендуемый финальный прогон, ~2.5 ч):
RENPY_SKIP_SPLASHSCREEN=1 renpy /workspace/game test qa_choice_matrix --report-detailed

# Быстрый вариант (skip fast; стабилен только при прогоне всей suite, не ::case):
RENPY_SKIP_SPLASHSCREEN=1 renpy /workspace/game test qa_choice_matrix_fast --report-detailed

# Один вариант (быстрая проверка генератора):
RENPY_SKIP_SPLASHSCREEN=1 renpy /workspace/game test qa_choice_matrix::cv_0000 --report-detailed
```

## Статус проверки

- `compile` rc=0; `cv_0000` (full) PASSED за ~9с.
- Полный прогон 989 testcase (~2.5 ч) — допустим как финальная проверка
  (по решению пользователя); в рамках этой сессии не запускался целиком.

## Ограничения

- `skip fast` при выборе одного testcase через `::cv_N` застревает на title-overlay
  (в `qa_routes` он работает только при прогоне всей suite); поэтому primary — `advance`.
- Тест изолированный (`run Jump` в лейбл), не сквозной. Сквозной путь без jump —
  `game/qa_e2e.rpy` (250 шагов, первый пункт в каждом меню).
- Варианты в дополнительных choice-экранах (`sprite_choice`/`portrait_choice`)
  не включены в реестр `menu:`; они покрыты в `qa_routes` выборочно.
