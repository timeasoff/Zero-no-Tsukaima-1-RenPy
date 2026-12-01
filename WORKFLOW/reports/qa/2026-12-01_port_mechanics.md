# QA: port mechanics (2026-12-01)

- Дата: 2026-12-01
- Commit: d2064c9 + правки селекторов QA (см. следующий коммит)
- Ren'Py SDK: 8.6.2.26112614 (локальный `D:\Soft\GAME\VN\renpy-8.5.2-sdk\renpy.exe`)
- Environment: Windows 11, `SDL_AUDIODRIVER=dummy`, `RENPY_SIMPLE_EXCEPTIONS=1`
- Scope: механика порта — развилки, симпатия, дата-гейты, роутинг, UI, ассеты-заглушки
- Languages: EN (qa_routes); языковые suite не запускались (это перевод)
- Test runner: встроенные Ren'Py testcases (`test qa_routes --nopersist --report-detailed`)
- Isolated save dir: `C:\Users\user\AppData\Local\Temp\opencode\renpy_qa\saves`

## Summary

- Test cases: **83 passed, 0 failed**, 15351 skipped (другие suite)
- Assertions: **85 passed, 0 failed**
- Test hooks: 2 passed
- Status: **PASSED**
- Покрытие: все 83 testcase в `qa_routes` (гейты tun/dele в 14 точках, выборы глав 1–10,
  compute_zero_route, маршруты 1–6,结局 точек, UI history, assets probe)

## Найденное и исправлено

### 1. Устаревшие текстовые селекторы в `qa_testcases.rpy` (4 падения, `ERROR` в тесте)

После правок типографики `... → …` и оформления мыслей через `th` селекторы
`advance until` ссылались на старый текст:

| Testcase | Было | Стало |
|---|---|---|
| `ch1_choice2_bad` | `Huh? Ah, no... Um, well, you see...` | `Huh? Ah, no… Um, well, you see…` |
| `ch11_5_gate_off` | `I gave her the notebook, but... she seemed distant. Haruna...` | с `…` |
| `ch14_4_gate_off` | `(So much happened today… I'm worn out.)` | `So much happened today… I'm worn out.` |
| `ch17_2_gate_off` | `(Who could it be at this hour…)` | `Who could it be at this hour…` |

**CLASSIFICATION.** `ERROR` (тест-харNESS), не дефект игры: сценарий выдаёт
актуальный текст, селектор — устаревший. **DISPOSITION.** `FIXED` (обновлены
только селекторы; текст игры не менялся).

### 2. Ограничение изолированного запуска (`BLOCKED`)

При запуске одного testcase (`test qa_routes.ch1_choice2_bad`) падают даже
те, что проходят в полном прогоне (`ch1_choice*_good`) — suite зависит от
предшествующего состояния. Выводы об игре по isolated-запуску не делались;
использован полный прогон.

## Not tested

- Языковые suite (`qa_languages`, `qa_i18n_*`) — это перевод, вне scope запроса.
- `qa_visual` — изображения, вне scope.
- Реальная слышимость звука (`SDL_AUDIODRIVER=dummy`).
- Сохранения/загрузка и rollback отдельными UI-testcase не прогонялись
  (в `qa_routes` есть `ui_history`).

## Follow-up

- Держать селекторы `qa_testcases.rpy` в синхроне с EN-базой после массовых
  правок текста (проверка `qa_routes` в pipeline перед релизом).
