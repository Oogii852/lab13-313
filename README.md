# Лаб 13 — Автомат тест үүсгэлт: Pynguin, Hypothesis, LLM

F.CSA313 — Программ хангамжийн чанарын баталгаа ба тест (2026)

- **Оюутан:** Бямбажавын Отгонсүх (Б.Отгонсүх)
- **Оюутны код:** B242270021
- **Бай модуль:** `calc.py` — лабын турш өөрчлөөгүй (`git diff Starter HEAD -- calc.py` хоосон)

## Орчин

```
$ python3 --version
Python 3.12.16
$ pip freeze | grep -iE "pynguin|hypothesis|pytest|mutmut"
hypothesis==6.170.36
mutmut==3.10.0
pynguin==0.48.0
pytest==8.4.2
pytest-cov==7.1.0
```

---

## Хэсэг A — Pynguin (хайлтад суурилсан)

```bash
export PYNGUIN_DANGER_AWARE=1
pynguin --project-path . --module-name calc --output-path tests_pynguin --maximum-search-time 60
pytest tests_pynguin --cov=calc --cov-branch --cov-report=term-missing --cov-report=json:results/cov-pynguin.json
python covpct.py results/cov-pynguin.json
```

| Хэмжүүр | Үр дүн |
|---|---|
| Үүссэн тест | 25 (`tests_pynguin/test_calc.py`) → **23 passed, 2 xfailed** (`results/pytest-pynguin.txt`) |
| Line | **39/39 = 100.0%** (`results/covpct-pynguin.txt`) |
| Branch | **30/30 = 100.0%** |
| Pynguin-ий дотоод хамралт | 0.9818 (`pynguin-report/statistics.csv` — bytecode түвшний өөрийн хэмжүүр) |

### Үүссэн тестүүдийн ажиглалт

- **`test_22`** — `scholarship(gpa_val=4, credits=14.999999999999998, has_violation=None) == 70`. Хайлт `credits >= 15` заагийн яг доорх float утгыг олсон нь гайхалтай — гэхдээ assertion нь «одоо 70 буцааж байна» гэсэн **regression** бүртгэл. Энэ удаад спецтэй таарч байгаа ч, хэрэв код буруу байсан бол буруу утгыг мөн адил «зөв» гэж хадгалах байсан.
- **`test_1`** — `gpa(scores={True}) == pytest.approx(0.0)`. `True` нь 1 гэж тооцогдож "F" болно. `test_3`, `test_5`, `test_13` нь `gpa(scores=b"\xd9!\xe9")` гэх мэт `bytes` дамжуулж ValueError хүлээдэг (байт бүр 0–255 тоо болох ба 100-аас их байт агуулсан тул). Хүн ийм оролт бичихгүй.
- **`test_4`** — `scholarship(gpa_val=2, credits=4137.04, has_violation=b"\x92\xdb}...")` — зөрчлийн тугт `bytes`, кредитэд 4137.04. `test_8` дотор `total_score(lab=complex(1254.0149, -751.5418), quiz1={}, quiz2="Wo\r...")`.
- **Хүний бичсэн тестээс ялгаа:** нэр утгагүй (`test_8`, `var_124`); зорилго, тайлбаргүй; давхардал олон (`test_8` ба `test_18` бараг ижил, `test_4` ба `test_17` эхлэл нь ижил); зааг утгуудыг (59.99/60, 89.99/90) зориуд сонгоогүй, хайлтаар олдсон санамсаргүй float-ууд (`8.681628332147131`); assertion бүр кодын **одоогийн** гаралтыг хуулсан.

### Pynguin өөрөө xfail тавьсан нь

`test_14` ба `test_24`-д Pynguin `@pytest.mark.xfail(strict=True)` тавьсан. Жишээ нь `test_14` нь `calc_.letter_grade(score=lambda *args, **kwargs: 552)` дуудна — `score < 0` харьцуулалт функц ба тоо хооронд хийгдэж `TypeError` гарна. Pynguin энэ exception-ийг хүлээгдсэн ValueError биш, «гэнэтийн» гэж үзээд тестийг xfail болгодог. `test_24` нь `total_score(att=calc_.scholarship, lab=(), ...)` — мөн `TypeError`. Энэ нь **алдаа олсон гэсэн үг биш**: спецэд зөвхөн тоон оролт тодорхойлогдсон, функц дамжуулах нь утгагүй оролт.

### Pynguin нуугдсан алдааг олсон уу? — Үгүй

25 тестийн аль нь ч `lab`-ийг 41–50 мужид өгөөгүй: `total_score`-ийн бүх дуудлагад `lab=False` (0), `lab=-1809`, `lab=813`, `lab=8.68...` эсвэл `complex`/`tuple` гэх мэт утгагүй төрөл байна. Аль ч тест алдаатай зан төлөвийг (жишээ нь `lab=45`-ыг хүлээн авах, эсвэл 100-аас их нийлбэр) «зөв» гэж assert хийгээгүй — тийм оролт үүсээгүй. Олсон байсан ч Pynguin-д oracle байхгүй тул `assert var == 110` гэж алдааг бэхжүүлэх байсан.

**Хамралт 100% гэдэг нь юу гэсэн үг вэ?** `calc.py`-гийн мөр бүр, салаа бүр (алдаатай `lab > 50` мөр ч) ядаж нэг удаа ажилласан гэсэн үг — алдааг илрүүлсэн гэсэн үг биш. Алдаатай мөр ажилласан ч зөв oracle-тэй (спецээс гаргасан хүлээгдэж буй утга) тулгаагүй, мөн 41–50 гэсэн «чухал» оролт сонгогдоогүй тул алдаа нуугдмал үлдсэн. Хамралт нь «тест хаана ажилласан»-ыг, харин алдаа илрүүлэх чадвар нь «оролт + oracle»-ийг хэмждэг.

---

## Хэсэг B — Hypothesis (шинж чанарт суурилсан)

Файл: `tests_hypothesis/test_properties.py` — 15 тест, 6 өөр төрлийн шинж чанар:

| # | Тест | Төрөл |
|---|---|---|
| 1 | `test_letter_grade_in_valid_set` | Гаралтын олонлог |
| 2 | `test_letter_grade_monotonic` | Монотон |
| 3 | `test_letter_grade_out_of_range_raises` | Алдааны гэрээ |
| 4 | `test_gpa_in_range` | Муж / инвариант |
| 5 | `test_gpa_metamorphic_permutation_and_duplication` | Метаморф |
| 6 | `test_gpa_empty_raises` | Алдааны гэрээ |
| 7 | `test_scholarship_output_set` | Гаралтын олонлог |
| 8 | `test_scholarship_monotonic_in_gpa` | Монотон |
| 9 | `test_scholarship_violation_always_zero` | Инвариант |
| 10 | `test_scholarship_invalid_input_raises` | Алдааны гэрээ (gpa доод/дээд, credits доод) |
| 11 | `test_total_score_always_0_100` | Муж / инвариант (5 талбарыг бүгдийг −5..60-аас) |
| 12 | `test_total_score_invalid_field_raises` | Алдааны гэрээ — att, quiz1, quiz2, exam (доод ба дээд тал) |
| 13 | `test_total_score_lab_below_0_raises` | Алдааны гэрээ — lab доод тал |
| 14 | `test_total_score_lab_above_40_raises` | Алдааны гэрээ — lab дээд тал |
| 15 | `test_total_score_is_sum_in_spec` | Oracle (хүчинтэй мужид = нийлбэр) |

Алдааны гэрээг талбар бүрд «НЭГ талбар мужаас гадуур, бусад нь хүчинтэй» байдлаар шалгасан. Бүх талбарыг зэрэг өргөн мужаас үүсгэвэл ихэнх жишээ өөр талбарын шалгалтаар ValueError өгч, `lab` = 41..50 + бусад нь хүчинтэй хослол ховор гардаг.

### Олдсон алдаа — хумисан (shrink) сөрөг жишээнүүд

`pytest tests_hypothesis 2>&1 | tee results/hypothesis-bug.txt` → **2 failed, 13 passed**:

```
E       Failed: DID NOT RAISE <class 'ValueError'>
E       Failing test case: test_total_score_lab_above_40_raises(
E           att=0,  # or any other generated value
E           lab=41,
E           quiz1=0,  # or any other generated value
E           quiz2=0,  # or any other generated value
E           exam=0,  # or any other generated value
E       )
E           These lines were always and only run by failing test cases:
E               .../calc.py:64
```

```
E       AssertionError: total_score=101 > 100
E       Failing test case: test_total_score_always_0_100(
E           att=1, lab=50, quiz1=10, quiz2=10, exam=30,
E       )
E       Highest target score: 110
```

**Алдааны тайлбар:** `calc.py`-гийн 63-р мөрөнд `if lab < 0 or lab > 50:` гэж шалгадаг, гэтэл спецификаци болон алдааны мессеж (64-р мөр) нь «Лаб 0-40». Тиймээс `lab` = 41..50 хүлээн авагдана:
1. Хүчингүй оролтод ValueError гарахгүй — Hypothesis заагийн яг дараагийн утга `lab=41` хүртэл хумисан. «Always and only run by failing test cases: calc.py:64» гэсэн мөр нь эдгээр жишээнд л алдааны мессежийн мөр ажиллаагүй гэдгийг заана.
2. «Буцаах утга ҮРГЭЛЖ 0-100» гэрээ зөрчигдөнө — хамгийн ихдээ 10+50+10+10+30 = **110** (`Highest target score: 110`). Hypothesis `att`-ийг 10-аас 1 хүртэл багасгаж, 100-аас яг давсан 101-ийн жишээ өгсөн.

**Анзаарсан зүйл:** `test_total_score_always_0_100` анхдагч 100 жишээтэй үед алдааг олохгүй байсан — 5 хувьсагч бүгд хүчинтэй мужид байх ба нийлбэр > 100 болох магадлал маш бага. `@settings(max_examples=1000)` ба `target(result)` (targeted PBT — гаралтыг ихэсгэх тийш чиглүүлэх) нэмсний дараа ажиллуулалт бүрд олдсон. Зөвхөн хүчинтэй 0..40 мужаас үүсгэсэн шинж чанар (`test_total_score_is_sum_in_spec`) алдааг хэзээ ч олохгүй — тэр нь ногоон.

### Сөрөг жишээг тогтоосон нь (@example + xfail)

Hypothesis санамсаргүй жишээ үүсгэдэг бөгөөд `.hypothesis/` сан `.gitignore`-д орсон тул багшийн clone дээр сөрөг жишээ дахин олдох баталгаагүй. Тиймээс хоёр тестэд:

```python
@pytest.mark.xfail(strict=True, reason="НУУЦ АЛДАА: calc.total_score нь lab>50 үед л ValueError өгдөг (спец: лаб 0-40). calc.py-г засахгүй.")
@example(att=0, lab=41, quiz1=0, quiz2=0, exam=0)          # test_total_score_lab_above_40_raises
@example(att=1, lab=50, quiz1=10, quiz2=10, exam=30)       # test_total_score_always_0_100
```

`@example` нь тухайн жишээг ажиллуулалт бүрд заавал шалгуулна; `strict=True` нь алдаа засагдвал тест `XPASS` болж унах тул «алдаа засагдсан, тэмдгийг ав» гэж өөрөө анхааруулна.

`pytest tests_hypothesis --cov=calc --cov-branch ...` → **13 passed, 2 xfailed** (`results/pytest-hypothesis.txt`)
`covpct.py results/cov-hypothesis.json` → **Line 39/39 = 100.0%, Branch 30/30 = 100.0%**

---

## Хэсэг C — LLM: хоёр AI туслахын уралдаан

Хоёр AI-д ижил prompt өгсөн. Prompt, загвар, огноо: `prompts/ai1.md`, `prompts/ai2.md`.

- **AI 1 — Claude** (Anthropic, Claude Opus 5.5, Claude Code), 2026-12-09
- **AI 2 — ChatGPT** (OpenAI, chatgpt.com), 2026-12-10

### Засварын бүртгэл (улаан тест бүрийг спецификацитай тулгасан)

Түүхий (засваргүй) хариултын гаралт: `results/ai1-raw-red.txt` (1 failed, 47 passed), `results/ai2-raw-red.txt` (1 failed, 55 passed).

| AI | Тест | Алдааны мөр | Аль нь буруу | Юу хийсэн |
|---|---|---|---|---|
| Claude | `test_total_score_out_of_range_raises[args3]` — `total_score(5, 41, 5, 5, 15)` | `Failed: DID NOT RAISE <class 'ValueError'>` | **Код** (спец: лаб 0-40, код `lab > 50`) | Устгаагүй, `xfail(strict=True)` |
| Claude (2-р давт.) | `test_total_score_lab_above_40_raises[41/45/50]`, `test_total_score_max_inputs_at_most_100` | `DID NOT RAISE` / `assert 110 <= 100` | **Код** | Бичихдээ шууд `xfail(strict=True)` |
| ChatGPT | `test_total_score_invalid[0-41-0-0-0]` | `Failed: DID NOT RAISE <class 'ValueError'>` | **Код** | Устгаагүй, `xfail(strict=True)` |
| ChatGPT | Анхны хариултын импорт `from grade_module import ...` | (ажиллуулбал `ModuleNotFoundError`) | **AI** — модулийн нэрийг зохиосон (hallucination) | Ажиллуулахаас өмнө `from calc import ...` болгож ЗАССАН |
| ChatGPT | Анхны хариулт файлын дундаас таслагдсан | — | **AI** | Бүтэн кодыг дахин авсан |
| ChatGPT (2-р давт.) | Хариултад `import` мөр байгаагүй | (ажиллуулбал `NameError: pytest`) | **AI** | Импортыг нэмж ЗАССАН |
| ChatGPT (2-р давт.) | `test_total_score_error_messages[args3-Лаб 0-40 хооронд]` (`lab=41`), `test_total_score_lab_50_must_raise_error` | `DID NOT RAISE` | **Код** | `xfail(strict=True)` |

Хасах шаардлагатай буруу хүлээгдэж буй утга (жишээ нь `letter_grade(89.99)`-ийг "A" гэх мэт) аль ч AI-д гараагүй. ChatGPT-ийн hallucination нь тестийн утгад биш, орчны таамаглалд (модулийн нэр, импорт) гарсан. Мөн ChatGPT «2 алдаа илэрнэ» гэж дүгнэсэн нь буруу — `lab > 50` гэсэн НЭГ алдаа бий, «нийт 110» нь түүний үр дагавар.

### Хэмжүүрээр давтсан нь

| Багц | Тест | Line | Branch | `pytest` |
|---|---|---|---|---|
| AI 1 өмнө (`cov-ai1-before.json`) | 48 | 39/39 = 100.0% | 30/30 = 100.0% | 47 passed, 1 xfailed |
| AI 1 дараа (`cov-ai1-after.json`) | 71 | 39/39 = 100.0% | 30/30 = 100.0% | 66 passed, 5 xfailed |
| AI 2 өмнө (`cov-ai2-before.json`) | 56 | 39/39 = 100.0% | 30/30 = 100.0% | 55 passed, 1 xfailed |
| AI 2 дараа (`cov-ai2-after.json`) | 76 | 39/39 = 100.0% | 30/30 = 100.0% | 73 passed, 3 xfailed |

Эхний давталтын дараа хоёр AI-гийн аль алинд нь term-missing-ийн `Missing` багана **хоосон** байсан — AI-д хэлэх дутуу мөр байгаагүй. Тиймээс давталтын хэмжүүрээр mutmut-ийн амьд үлдсэн мутантуудыг өгсөн (prompt-ууд `prompts/`-д): алдааны мессежийг шалгаагүй, `lab > 50` → `lab >= 50` зааг, ChatGPT-д `gpa_val = 0` зааг. Хамралт давталтын өмнө ба дараа ижил 100% байгаа нь хамралт энэ үе шатанд ялгаа гаргах хэмжүүр байхаа больсныг харуулна.

**AI нуугдсан алдааг олсон уу? — Хоёулаа ТИЙМ**, эхний давталтаас. Учир нь prompt-д docstring-спецификаци байсан: AI хүлээгдэж буй утгыг кодоос биш спецээс («лаб 0-40») авч, `lab = 41` тест бичсэн. Спецгүйгээр зөвхөн кодыг өгвөл AI `lab > 50`-ийг л зөв гэж үзээд `lab = 51`-ийг алдаа гэж шалгах байсан — Pynguin-ий адил кодын одоогийн зан төлөвийг хуулна. ChatGPT-ийн `test_total_score_never_exceeds_100` нь хүчинтэй `(10, 40, 10, 10, 30)`-г ашигласан тул «≤ 100» гэрээг зөрчих жишээг (lab = 50) өгөөгүй; Claude-ийн 2-р давталтын `(10, 50, 10, 10, 30)` тест нь түүнийг барьсан.

---

## Харьцуулалт

Тоо бүр `results/`-ийн JSON-оос (`covpct.py`), AI-д давталтын дараах багцаар:

| Арга | Line % | Branch % | Нуугдсан алдааг олсон уу? |
|---|---|---|---|
| Pynguin | 39/39 = 100.0% | 30/30 = 100.0% | **Үгүй** — 41–50 мужийн `lab` үүсгээгүй, oracle байхгүй |
| Hypothesis | 39/39 = 100.0% | 30/30 = 100.0% | **Тийм** — `lab=41`; `(1, 50, 10, 10, 30) → 101` |
| AI 1 (Claude) | 39/39 = 100.0% | 30/30 = 100.0% | **Тийм** — 1-р давталтаас `total_score(5, 41, 5, 5, 15)` |
| AI 2 (ChatGPT) | 39/39 = 100.0% | 30/30 = 100.0% | **Тийм** — 1-р давталтаас `total_score(0, 41, 0, 0, 0)` |

### Нэмэлт даалгавар — mutation шүүлтүүр (mutmut 3.10, 107 мутант)

`pyproject.toml`-ын `pytest_add_cli_args_test_selection`-д багцаа бичиж `mutmut run`, `mutmut results` (`results/mutmut-<багц>.txt`):

| Багц | Killed | Survived | Mutation score |
|---|---|---|---|
| Pynguin | 43 | 64 | **43/107 = 40.2%** |
| Hypothesis | 57 | 50 | **57/107 = 53.3%** |
| AI 1 (Claude) — 1-р давталт | 81 | 26 | 81/107 = 75.7% |
| AI 1 (Claude) — 2-р давталтын дараа | 107 | 0 | **107/107 = 100.0%** |
| AI 2 (ChatGPT) — 1-р давталт | 78 | 29 | 78/107 = 72.9% |
| AI 2 (ChatGPT) — 2-р давталтын дараа | 99 | 8 | **99/107 = 92.5%** |

**Хамралтын хүснэгттэй зөрж байна уу? — Тийм, хүчтэй зөрж байна.** Дөрвөн багц бүгд Line/Branch 100% хамралттай мөртлөө мутант алах чадвар нь эрс ялгаатай:
- **Pynguin хамгийн сул** — assertion нь санамсаргүй оролтын (`bytes`, `complex`, `8.68...`) одоогийн гаралтыг хуулдаг тул `>=` → `>` гэх мэт заагийн мутант, алдааны мессежийн мутантууд амьд үлддэг.
- **Hypothesis** — шинж чанарууд нь сул oracle («олонлогт байна», «монотон»): жишээ нь `gpa_val >= 3.8 and credits >= 15`-ийг `or` болгосон мутант гаралтын олонлог ч, монотон шинжийг ч зөрчдөггүй тул амьд. Алдааны мессежийг шалгадаггүй.
- **AI-гийн жишээнд суурилсан тестүүд хамгийн хүчтэй** — зааг дээрх яг хүлээгдэж буй утгыг (89.99 → "B", 3.79 → 70) шалгадаг. Mutmut-ын хэмжүүрээр давтсаны дараа Claude 107/107 хүрсэн. ChatGPT-д 8 мутант үлдсэн: 6 нь `"XXЛаб 0-40 хоорондXX"` маягийн мессеж — `pytest.raises(match=...)` нь `re.search` (хэсэгчилсэн таарц) хийдэг тул `^...$` зангуугүй бол илүүдэл тэмдэгтийг барихгүй; 2 нь `gpa_val < 0` → `<= 0` / `< 1` — ChatGPT prompt-ын `gpa_val = 0` заагийн хүсэлтийг орхигдуулсан.

---

## Дүгнэлт

1. Pynguin 60 секундэд хүний оролцоогүйгээр 25 тест, 100% line/branch хамралт гаргасан нь тестгүй хуучин кодыг рефакторинг хийхээс өмнө regression «хамгаалалтын тор» болгоход хамгийн хурдан арга.
2. Гэвч Pynguin-ий assertion-ууд кодын одоогийн зан төлөвийг бүртгэдэг тул спецээс зөрсөн алдааг олж чадаагүй — 100% хамралттай байхад нуугдсан `lab > 50` алдаа илрээгүй, mutation score нь ердөө 43/107 = 40.2%.
3. Hypothesis нуугдсан алдааг олсон бөгөөд shrinking нь `lab=41` гэсэн хамгийн цэвэр сөрөг жишээг өгснөөр алдааны шалтгааныг (заагийн тоо) шууд харуулсан.
4. Гэхдээ Hypothesis-ийн амжилт стратегийн загвараас хамаарсан: зөвхөн хүчинтэй мужаас үүсгэвэл олдохгүй, 5 талбарыг зэрэг өргөн мужаас үүсгэвэл ховор олдоно — «нэг талбар гадуур» стратеги, `target()` хэрэгтэй болсон; мөн шинж чанарууд нь сул oracle тул mutation score 57/107 = 53.3% байв.
5. Хоёр AI (Claude, ChatGPT) спецификацитай үед зааг утга, алдааны замуудыг хурдан бичиж, алдааг эхний давталтаас олсон; oracle-ийг кодоос биш docstring-оос авсан нь гол шалтгаан — спецгүй бол кодыг л хуулах байсан.
6. Гэвч AI-гийн гаралтыг шалгалгүй хүлээн авах эрсдэлтэй: ChatGPT байхгүй модулийн нэр (`grade_module`) зохиосон, импортгүй код өгсөн, хүссэн `gpa_val = 0` заагийг орхигдуулсан — улаан тест бүрийг «AI буруу юу, код буруу юу» гэж спецтэй тулгах шаардлагатай.
7. Хамралт өндөр = алдаа олдоно гэсэн үг **биш**: дөрвөн багц бүгд 100% хамралттай ч Pynguin алдаа олоогүй, mutation score 43/107 = 40.2%-ээс 107/107 = 100.0% хүртэл ялгаатай.
8. Лекц 9-ийн хамралтын шалгуур «мөр, салаа ажилласан эсэх»-ийг, Лекц 11-ийн mutation testing «тест алдааг ялгаж чадах эсэх»-ийг хэмждэг — алдааг илрүүлэхэд зөв оролт ба зөв oracle хоёулаа хэрэгтэй.
9. Хэрэглээ: тестгүй хуучин код, рефакторингийн өмнө — Pynguin; муж, инвариант, математик дүрэмтэй бизнес логик (тооцоолуур, санхүү, парсер) — Hypothesis; тодорхой спецтэй шинэ функц — LLM, гэхдээ coverage ба mutation хэмжүүрээр давтаж шалгана.
10. Хамгийн үр дүнтэй нь хослол: LLM-ийн жишээн тест + Hypothesis-ийн шинж чанар + mutation testing-ээр сул газрыг шүүх.

---

## Бүтэц

```
calc.py (өөрчлөөгүй), requirements.txt, pyproject.toml, covpct.py, .gitignore
tests_pynguin/test_calc.py               # A — Pynguin
pynguin-report/                          # Pynguin-ий тохиргоо, статистик
tests_hypothesis/test_properties.py      # B — Hypothesis
tests_ai1/, tests_ai2/                   # C — Claude, ChatGPT (1-р ба 2-р давталт)
prompts/ai1.md, prompts/ai2.md           # C — prompt, загвар, огноо
results/                                 # бүх гаралт: pytest, covpct, cov-*.json, mutmut, env
```

Бүх багцыг ажиллуулахад (`results/pytest-all.txt`): **175 passed, 12 xfailed**.
