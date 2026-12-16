"""
Хэсэг B — Hypothesis: calc.py-гийн шинж чанарт суурилсан тестүүд.

Ашигласан шинж чанарын төрлүүд (Лекц 13-ын каталог):
  1. Гаралтын олонлог      — letter_grade, scholarship
  2. Муж / инвариант        — gpa, total_score
  3. Алдааны гэрээ          — letter_grade, gpa, scholarship, total_score (талбар бүрд, доод ба дээд тал)
  4. Монотон               — letter_grade, scholarship
  5. Метаморф              — gpa (дарааллаас хамаарахгүй, давхардуулахад өөрчлөгдөхгүй)
  6. Oracle                — total_score хүчинтэй мужид = нийлбэр
"""
import math

import pytest
from hypothesis import example, given, settings, target, strategies as st

import calc

GRADES = {"A", "B", "C", "D", "F"}
ORDER = {"F": 0, "D": 1, "C": 2, "B": 3, "A": 4}

valid_score = st.floats(min_value=0, max_value=100, allow_nan=False)
valid_gpa = st.floats(min_value=0, max_value=4, allow_nan=False)
valid_credits = st.integers(min_value=0, max_value=40)

# total_score-ийн мужийг спецификациас ӨРГӨН авна (-5..60)
wide = st.integers(min_value=-5, max_value=60)

# Спецификацийн дагуух хүчинтэй муж
SPEC_RANGES = {"att": (0, 10), "lab": (0, 40), "quiz1": (0, 10), "quiz2": (0, 10), "exam": (0, 30)}

BUG = pytest.mark.xfail(
    strict=True,
    reason="НУУЦ АЛДАА: calc.total_score нь lab>50 үед л ValueError өгдөг (спец: лаб 0-40). calc.py-г засахгүй.",
)


# ---------------------------------------------------------------- letter_grade
# 1. Гаралтын олонлог
@given(score=valid_score)
def test_letter_grade_in_valid_set(score):
    assert calc.letter_grade(score) in GRADES


# 4. Монотон: оноо өсөхөд дүн буурахгүй
@given(a=valid_score, b=valid_score)
def test_letter_grade_monotonic(a, b):
    lo, hi = sorted((a, b))
    assert ORDER[calc.letter_grade(lo)] <= ORDER[calc.letter_grade(hi)]


# 3. Алдааны гэрээ: 0-100-аас гадуур бол ValueError
@given(score=st.one_of(st.floats(max_value=-0.001, allow_nan=False, allow_infinity=False),
                       st.floats(min_value=100.001, allow_nan=False, allow_infinity=False)))
def test_letter_grade_out_of_range_raises(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


# ------------------------------------------------------------------------- gpa
# 2. Муж / инвариант: голч 0..4 хооронд
@given(scores=st.lists(valid_score, min_size=1, max_size=20))
def test_gpa_in_range(scores):
    assert 0 <= calc.gpa(scores) <= 4


# 5. Метаморф: дараалал солих, жагсаалтыг давхардуулах нь голчийг өөрчлөхгүй
@given(scores=st.lists(valid_score, min_size=1, max_size=20), data=st.data())
def test_gpa_metamorphic_permutation_and_duplication(scores, data):
    shuffled = data.draw(st.permutations(scores))
    base = calc.gpa(scores)
    assert math.isclose(calc.gpa(shuffled), base)
    assert math.isclose(calc.gpa(scores + scores), base)


# 3. Алдааны гэрээ: хоосон жагсаалтад ValueError
def test_gpa_empty_raises():
    with pytest.raises(ValueError):
        calc.gpa([])


# --------------------------------------------------------------- scholarship
# 1. Гаралтын олонлог
@given(g=valid_gpa, c=valid_credits, v=st.booleans())
def test_scholarship_output_set(g, c, v):
    assert calc.scholarship(g, c, v) in {0, 50, 70, 100}


# 4. Монотон: gpa өсөхөд (зөрчилгүй, кредит тогтмол) тэтгэлэг буурахгүй
@given(g1=valid_gpa, g2=valid_gpa, c=valid_credits)
def test_scholarship_monotonic_in_gpa(g1, g2, c):
    lo, hi = sorted((g1, g2))
    assert calc.scholarship(lo, c, False) <= calc.scholarship(hi, c, False)


# 2. Инвариант: зөрчилтэй бол үргэлж 0
@given(g=valid_gpa, c=valid_credits)
def test_scholarship_violation_always_zero(g, c):
    assert calc.scholarship(g, c, True) == 0


# 3. Алдааны гэрээ: gpa 0-4, credits 0+ гадуур бол ValueError
@given(data=st.data(), side=st.sampled_from(["gpa_low", "gpa_high", "credits_low"]))
def test_scholarship_invalid_input_raises(data, side):
    g = data.draw(valid_gpa, label="gpa")
    c = data.draw(valid_credits, label="credits")
    if side == "gpa_low":
        g = data.draw(st.floats(min_value=-10, max_value=-0.001), label="gpa (доор)")
    elif side == "gpa_high":
        g = data.draw(st.floats(min_value=4.001, max_value=10), label="gpa (дээр)")
    else:
        c = data.draw(st.integers(min_value=-10, max_value=-1), label="credits (доор)")
    with pytest.raises(ValueError):
        calc.scholarship(g, c, False)


# --------------------------------------------------------------- total_score
def _valid_kwargs(data):
    return {k: data.draw(st.integers(lo, hi), label=k) for k, (lo, hi) in SPEC_RANGES.items()}


def _outside(field):
    lo, hi = SPEC_RANGES[field]
    return wide.filter(lambda x: x < lo or x > hi)


# 2. Муж / инвариант: буцаах утга ҮРГЭЛЖ 0-100 (5 талбарыг бүгдийг өргөн мужаас)
# Анхдагч 100 жишээнд «бүгд хүчинтэй + нийлбэр > 100» хослол ховор тул олдохгүй байсан ->
# max_examples нэмж, target()-ээр (targeted PBT) их үр дүн рүү чиглүүлэв.
@BUG
@example(att=1, lab=50, quiz1=10, quiz2=10, exam=30)
@settings(max_examples=1000)
@given(att=wide, lab=wide, quiz1=wide, quiz2=wide, exam=wide)
def test_total_score_always_0_100(att, lab, quiz1, quiz2, exam):
    try:
        result = calc.total_score(att, lab, quiz1, quiz2, exam)
    except ValueError:
        return  # хүчингүй оролтыг татгалзсан — зөв
    target(float(result))
    assert 0 <= result <= 100, f"total_score={result} > 100"


# 3. Алдааны гэрээ — ТАЛБАР БҮРД: НЭГ талбар мужаас гадуур (доод БА дээд тал), бусад нь хүчинтэй
# 3a. att, quiz1, quiz2, exam (доод ба дээд тал)
@given(field=st.sampled_from(["att", "quiz1", "quiz2", "exam"]), data=st.data())
def test_total_score_invalid_field_raises(field, data):
    kwargs = _valid_kwargs(data)
    kwargs[field] = data.draw(_outside(field), label=f"{field} (гадуур)")
    with pytest.raises(ValueError):
        calc.total_score(**kwargs)


# 3b. lab — доод тал (< 0)
@given(data=st.data(), lab=st.integers(-5, -1))
def test_total_score_lab_below_0_raises(data, lab):
    kwargs = _valid_kwargs(data)
    kwargs["lab"] = lab
    with pytest.raises(ValueError):
        calc.total_score(**kwargs)


# 3c. lab — дээд тал (> 40)
@BUG
@example(att=0, lab=41, quiz1=0, quiz2=0, exam=0)
@given(att=st.integers(0, 10), lab=st.integers(41, 60), quiz1=st.integers(0, 10),
       quiz2=st.integers(0, 10), exam=st.integers(0, 30))
def test_total_score_lab_above_40_raises(att, lab, quiz1, quiz2, exam):
    with pytest.raises(ValueError):
        calc.total_score(att, lab, quiz1, quiz2, exam)


# 6. Oracle: хүчинтэй мужид үр дүн = бүрэлдэхүүн хэсгүүдийн нийлбэр
@given(att=st.integers(0, 10), lab=st.integers(0, 40), quiz1=st.integers(0, 10),
       quiz2=st.integers(0, 10), exam=st.integers(0, 30))
def test_total_score_is_sum_in_spec(att, lab, quiz1, quiz2, exam):
    assert calc.total_score(att, lab, quiz1, quiz2, exam) == att + lab + quiz1 + quiz2 + exam
