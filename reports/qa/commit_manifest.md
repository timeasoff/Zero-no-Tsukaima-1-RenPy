# Манифест изменений QA (2026-11-20)

Набор файлов для одного коммита (20 по состоянию 2026-11-20):

## Продакшн-код (2 файла, Minimal-to-Pass)
- `game/definitions.rpy` — 4 image-алиаса `s 3* → chara/aislop/s 4*.webp` (по `sprite_id_map.csv`, блок 423; `s 3 happy` не переопределён).
- `game/scripts/features/show_sprites.rpy` — пустой список/кортеж = снять всех; логируемый fallback на базовую позу при отсутствии эмоции (`[QA][SPRITE-FALLBACK]`).

## Тесты (1 файл)
- `game/qa_testcases.rpy` — 49 testcase qa_routes + 2 qa_languages + 1 qa_visual.

## Отчёты (18 в reports/qa/ + журнал)
- `reports/qa/README.md`, `2026-11-20_routes_inventory.md`, `2026-11-20_route_map.md`,
  `2026-11-20_sympathy_crosscheck.md`, `2026-11-20_ch{0..10}_runtime.md`,
  `2026-11-20_ch_extra_runtime.md`.
- `reports/qa/2026-11-20_conditions_crosscheck.md`, `reports/qa/commit_manifest.md`.
- `reports/log.md` — все DETECT→…→RECORD записи.

## Автосгенерированные отчёты проверок
- `reports/check_project.md`, `reports/check_renpy_syntax.md`,
  `reports/check_typography_ru_ch{0..10,extra}.md` (результаты scoped-прогонов).
- `reports/bg_placeholders.md` — помечен в git status из-за CRLF, но `git diff` пуст:
  содержимое идентично HEAD, в коммит НЕ входит.

## Не входит
- `game/tests/screenshots/qa/*.png`, `.tmp/renpy_qa/*` — временные артефакты/скриншоты (не коммитятся).
- `game/images/`, `game/audio/` — медиа-junction вне git.

## Предлагаемое сообщение коммита

```
test(qa): runtime route coverage + fix sprite defects

- add game/qa_testcases.rpy: 49 route/state tests, 2 language tests, 1 visual
- report per chapter in reports/qa, full route map, sympathy crosscheck
- fix show_sprites(()) → hide all; fallback for missing emotion sprites
- add s 4→s 3 sprite aliases per sprite_id_map.csv
```
