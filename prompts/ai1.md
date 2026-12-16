# AI 1 — Claude

- **AI туслах:** Claude (Anthropic), загвар **Claude Opus 5.5** (`claude-opus-5-5`), Claude Code орчноор
- **Огноо:** 2026-12-09
- **Оролт:** `calc.py` бүтнээрээ (docstring-спецификацитай нь)

## Prompt 1 — 1-р давталт → `tests_ai1/test_calc_ai1.py`

```
Энэ Python модульд орчин үеийн pytest тестүүд бич: зааг утгууд, алдааны замууд,
parametrize ашигла. Спецификаци нь docstring-д бий.

<calc.py-гийн бүтэн агуулга>
```

Үр дүн: 48 тест. Ажиллуулахад 1 улаан (`test_total_score_out_of_range_raises[args3]`, `total_score(5, 41, 5, 5, 15)` → DID NOT RAISE) — results/ai1-raw-red.txt.

## Prompt 2 — 2-р давталт (хэмжүүрээр) → `tests_ai1/test_calc_ai1_iter2.py`

1-р давталтын дараа term-missing-ийн `Missing` багана хоосон (Line 100%, Branch 100%) байсан тул
дутуу мөр өгөх боломжгүй — хэмжүүрээр mutmut-ийн амьд мутантуудыг өгсөн:

```
mutmut-аар 107-оос 26 мутант амьд үлдлээ: ValueError-ийн мессежийг None/жижиг үсгээр
солиход тест унахгүй байна, мөн total_score-д `lab > 50` -> `lab >= 50` мутант амьд.
Эдгээрийг алах нэмэлт тест бич.
```

Үр дүн: 23 нэмэлт тест (мессежийг `match="^...$"`-ээр, дээд заагууд, lab = 41/45/50, `(10, 50, 10, 10, 30) <= 100`).
