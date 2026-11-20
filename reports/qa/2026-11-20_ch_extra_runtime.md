# QA: extra-главы (chapter_90/91, sp_l1/sp_d1/sp90/sp91)

- Дата: 2026-11-20
- Scope: `game/chapters/extra/`
- Статус: ⚠️ частично

## Тесты
- `ch1_extra_gate_on` — PASS: при `zero_tundele >= 211` и слоте 0 вызывается `sp_l1`; инкременты подтверждены.
- `ch1_extra_gate_off` — PASS: при `zero_tundele < 211` показывается `portrait_choice_screen`, `sp_l1` не вызывается.

## Findings
- Портировано только `sp_l1` (слот 0 дэре).
- chapter_90 (`< 40`) и слоты 1–5 chapter_91 остаются OPEN → fallthrough в обычную дату (`routes.md` §4). Слот 0 дэре (`sp_l1`) портирован и покрыт тестами.
- `sp90`/`sp91` содержат массовые `fade_fx("id(16x..21x)")` — прямые E2E не выполнялись.

## Ограничения
- Для полного покрытия нужно портировать chapter_90/91 и добавить тесты на каждый слот.
