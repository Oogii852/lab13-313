"""
Хэсэг C — AI 2: ChatGPT — 1-р давталт.
Prompt нь AI 1-тэй ижил (+ calc.py бүтнээрээ). Засвар: ChatGPT анх `from grade_module import ...`
гэж байхгүй модулийн нэр зохиосныг `from calc import ...` болгосон; `(0, 41, 0, 0, 0)` нь
нуугдсан алдааг илрүүлдэг тул xfail(strict=True) болгосон. Бусад тест өөрчлөлтгүй.
"""
import pytest

from calc import letter_grade, gpa, scholarship, total_score


# 1. LETTER GRADE

@pytest.mark.parametrize("score, expected", [
    (0, "F"),
    (59.99, "F"),
    (60, "D"),
    (69.99, "D"),
    (70, "C"),
    (79.99, "C"),
    (80, "B"),
    (89.99, "B"),
    (90, "A"),
    (100, "A"),
])
def test_letter_grade_boundaries(score, expected):
    assert letter_grade(score) == expected


@pytest.mark.parametrize("score", [-1, -0.01, 100.01, 101])
def test_letter_grade_invalid(score):
    with pytest.raises(ValueError):
        letter_grade(score)


# 2. GPA

@pytest.mark.parametrize("scores, expected", [
    ([95], 4.0),
    ([85], 3.0),
    ([75], 2.0),
    ([65], 1.0),
    ([50], 0.0),
    ([95, 85], 3.5),
    ([95, 85, 75, 65], 2.5),
])
def test_gpa_valid(scores, expected):
    assert gpa(scores) == pytest.approx(expected)


def test_gpa_empty():
    with pytest.raises(ValueError):
        gpa([])


@pytest.mark.parametrize("scores", [
    [-1],
    [101],
    [90, -5],
    [80, 110],
])
def test_gpa_invalid(scores):
    with pytest.raises(ValueError):
        gpa(scores)


# 3. SCHOLARSHIP

@pytest.mark.parametrize(
    "gpa_val, credits, violation, expected",
    [
        (3.8, 15, False, 100),
        (4.0, 20, False, 100),
        (3.79, 15, False, 70),
        (3.4, 12, False, 70),
        (3.39, 12, False, 50),
        (3.0, 0, False, 50),
        (2.99, 15, False, 0),
        (4.0, 20, True, 0),
    ]
)
def test_scholarship_valid(
    gpa_val, credits, violation, expected
):
    assert scholarship(gpa_val, credits, violation) == expected


@pytest.mark.parametrize("gpa_val, credits", [
    (-0.1, 15),
    (4.1, 15),
    (3.5, -1),
])
def test_scholarship_invalid(gpa_val, credits):
    with pytest.raises(ValueError):
        scholarship(gpa_val, credits, False)


# 4. TOTAL SCORE

@pytest.mark.parametrize(
    "att, lab, quiz1, quiz2, exam, expected",
    [
        (0, 0, 0, 0, 0, 0),
        (10, 40, 10, 10, 30, 100),
        (5, 20, 5, 5, 15, 50),
        (10, 0, 0, 0, 0, 10),
        (0, 40, 0, 0, 0, 40),
        (0, 0, 10, 0, 0, 10),
        (0, 0, 0, 10, 0, 10),
        (0, 0, 0, 0, 30, 30),
    ]
)
def test_total_score_valid(
    att, lab, quiz1, quiz2, exam, expected
):
    result = total_score(att, lab, quiz1, quiz2, exam)

    assert result == expected
    assert 0 <= result <= 100


@pytest.mark.parametrize(
    "att, lab, quiz1, quiz2, exam",
    [
        (-1, 0, 0, 0, 0),
        (11, 0, 0, 0, 0),
        (0, -1, 0, 0, 0),
        pytest.param(0, 41, 0, 0, 0, marks=pytest.mark.xfail(
            strict=True, reason="НУУЦ АЛДАА: calc.py lab>50 шалгадаг, спец 0-40")),
        (0, 0, -1, 0, 0),
        (0, 0, 11, 0, 0),
        (0, 0, 0, -1, 0),
        (0, 0, 0, 11, 0),
        (0, 0, 0, 0, -1),
        (0, 0, 0, 0, 31),
    ]
)
def test_total_score_invalid(
    att, lab, quiz1, quiz2, exam
):
    with pytest.raises(ValueError):
        total_score(att, lab, quiz1, quiz2, exam)


def test_total_score_never_exceeds_100():
    result = total_score(10, 40, 10, 10, 30)
    assert result <= 100
