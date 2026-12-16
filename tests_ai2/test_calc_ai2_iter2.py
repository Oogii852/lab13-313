"""
Хэсэг C — AI 2: ChatGPT — 2-р давталт (хэмжүүрээр: mutmut-ийн амьд мутантууд).
Засвар: ChatGPT-ийн хариултад import мөр байгаагүй тул нэмсэн; ((0, 41, 0, 0, 0), "Лаб...")
ба test_total_score_lab_50_must_raise_error нь нуугдсан алдаанаас болж унадаг тул
xfail(strict=True) болгосон. Бусад тест өөрчлөлтгүй.
"""
import pytest

from calc import letter_grade, gpa, scholarship, total_score


# ==========================================
# 5. EXACT ERROR MESSAGE TESTS
# ==========================================

@pytest.mark.parametrize("score, expected_message", [
    (-1, r"Оноо 0-100 хооронд байх ёстой: -1"),
    (101, r"Оноо 0-100 хооронд байх ёстой: 101"),
])
def test_letter_grade_error_message(score, expected_message):
    with pytest.raises(ValueError, match=expected_message):
        letter_grade(score)


def test_gpa_empty_error_message():
    with pytest.raises(
        ValueError,
        match="Дүнгүй голч бодох боломжгүй"
    ):
        gpa([])


@pytest.mark.parametrize("scores", [
    [-1],
    [101],
])
def test_gpa_invalid_error_message(scores):
    with pytest.raises(
        ValueError,
        match=r"Оноо 0-100 хооронд байх ёстой"
    ):
        gpa(scores)


@pytest.mark.parametrize("gpa_val, credits", [
    (-1, 15),
    (5, 15),
    (3.5, -1),
])
def test_scholarship_error_message(gpa_val, credits):
    with pytest.raises(ValueError, match="Буруу оролт"):
        scholarship(gpa_val, credits, False)


@pytest.mark.parametrize(
    "args, expected_message",
    [
        ((-1, 0, 0, 0, 0), "Ирц 0-10 хооронд"),
        ((11, 0, 0, 0, 0), "Ирц 0-10 хооронд"),
        ((0, -1, 0, 0, 0), "Лаб 0-40 хооронд"),
        pytest.param((0, 41, 0, 0, 0), "Лаб 0-40 хооронд", marks=pytest.mark.xfail(
            strict=True, reason="НУУЦ АЛДАА: calc.py lab>50 шалгадаг, спец 0-40")),
        ((0, 0, -1, 0, 0), "Сорил 0-10 хооронд"),
        ((0, 0, 11, 0, 0), "Сорил 0-10 хооронд"),
        ((0, 0, 0, -1, 0), "Сорил 0-10 хооронд"),
        ((0, 0, 0, 11, 0), "Сорил 0-10 хооронд"),
        ((0, 0, 0, 0, -1), "Шалгалт 0-30 хооронд"),
        ((0, 0, 0, 0, 31), "Шалгалт 0-30 хооронд"),
    ]
)
def test_total_score_error_messages(args, expected_message):
    with pytest.raises(ValueError, match=expected_message):
        total_score(*args)


# ==========================================
# 6. LAB UPPER BOUNDARY MUTANTS
# ==========================================

@pytest.mark.xfail(strict=True, reason="НУУЦ АЛДАА: calc.py lab=50-ийг хүлээн авдаг, спец 0-40")
def test_total_score_lab_50_must_raise_error():
    with pytest.raises(
        ValueError,
        match="Лаб 0-40 хооронд"
    ):
        total_score(0, 50, 0, 0, 0)


def test_total_score_lab_51_must_raise_error():
    with pytest.raises(
        ValueError,
        match="Лаб 0-40 хооронд"
    ):
        total_score(0, 51, 0, 0, 0)
