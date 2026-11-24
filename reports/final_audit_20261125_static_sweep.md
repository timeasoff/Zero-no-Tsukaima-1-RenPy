# Полный статический sweep по всем главам (2026-11-25)

124 CLI-запуска: `check_assets`, `check_placeholders`, `check_typography --lang ru`,
`check_renpy_syntax` для глав 0–28 + extra и глобально.

| Утилита | Запусков | Результат |
|---|---:|---|
| `check_assets.py` | 31 | 15 801 `VOICE_MISSING` — **FALSE POSITIVE**: `game/audio` — junction, отсутствующий в этом ворктриве; все файлы есть во внешнем хранилище (15 829). 1 `ROWS_NOT_CONSUMED` — USER DECISION (см. ниже) |
| `check_placeholders.py` | 31 | 1 190 `ID_UNNAMED` — **FALSE POSITIVE**: `id(K)` —легальная заглушка, `filename` заполняет человек; `ID_UNKNOWN`/`ID_PLACEHOLDER` = 0 |
| `check_typography.py --lang ru` | 31 | 0 находок |
| `check_renpy_syntax.py` | 31 | 0 ошибок |

## Классификация
- `VOICE_MISSING`, `ID_UNNAMED` — `PRESERVED — FUNCTIONAL` / `PRESERVED — JA/design`.
- `ROWS_NOT_CONSUMED`: узкий regex `check_assets.py` не распознаёт пометки `USED ch90`
  и т.п.; по корректному правилу остаётся 4 741 id, использованный в сценарии, но
  с активной строкой в `transcriptions_ja_ru.csv`. `USER DECISION` — массовая правка CSV
  или исправление regex утилиты; на игру не влияет.
- `check_project.py`: 264 W1 (256 stale UI + 8 мёртвые `[Move]`-записи) — FALSE POSITIVE /
  PRESERVED — FUNCTIONAL; 28 I1 — информационные расхождения счётчиков.

## Итог
**Реальных дефектов порта не найдено.** Production-код, TL и JA не изменялись; удалений нет.
`check_project.py` → `errors=0 warnings=292 info=6`, **RESULT: OK**.
