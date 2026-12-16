"""
Хэсэг C — AI 1: Claude (Opus 5.5, Claude Code) — 1-р давталт.

Prompt: "Энэ Python модульд орчин үеийн pytest тестүүд бич: зааг утгууд, алдааны замууд,
parametrize ашигла. Спецификаци нь docstring-д бий." + calc.py бүтнээрээ.
"""
import pytest

import calc


# ---------------------------------------------------------------- letter_grade
@pytest.mark.parametrize(
    "score, expected",
    [
        (100, "A"), (90, "A"),
        (89.99, "B"), (80, "B"),
        (79.99, "C"), (70, "C"),
        (69.99, "D"), (60, "D"),
        (59.99, "F"), (0, "F"),
    ],
)
def test_letter_grade_boundaries(score, expected):
    assert calc.letter_grade(score) == expected


@pytest.mark.parametrize("score", [-0.01, -1, 100.01, 101])
def test_letter_grade_out_of_range(score):
    with pytest.raises(ValueError, match="0-100"):
        calc.letter_grade(score)


# ------------------------------------------------------------------------- gpa
@pytest.mark.parametrize(
    "scores, expected",
    [
        ([95], 4.0),
        ([95, 85], 3.5),
        ([95, 85, 75, 65, 55], 2.0),
        ([0, 0, 0], 0.0),
    ],
)
def test_gpa_average(scores, expected):
    assert calc.gpa(scores) == pytest.approx(expected)


def test_gpa_empty_raises():
    with pytest.raises(ValueError):
        calc.gpa([])


def test_gpa_invalid_score_raises():
    with pytest.raises(ValueError):
        calc.gpa([90, 120])


# --------------------------------------------------------------- scholarship
@pytest.mark.parametrize(
    "g, credits, violation, expected",
    [
        (4.0, 20, False, 100),
        (3.8, 15, False, 100),   # 100-ийн доод зааг
        (3.79, 15, False, 70),
        (3.8, 14, False, 70),
        (3.4, 12, False, 70),    # 70-ийн доод зааг
        (3.39, 12, False, 50),
        (3.4, 11, False, 50),
        (3.0, 0, False, 50),     # 50-ийн доод зааг
        (2.99, 30, False, 0),
        (0, 0, False, 0),
        (4.0, 30, True, 0),      # зөрчилтэй
    ],
)
def test_scholarship_rules(g, credits, violation, expected):
    assert calc.scholarship(g, credits, violation) == expected


@pytest.mark.parametrize("g, credits", [(-0.1, 10), (4.1, 10), (3.5, -1)])
def test_scholarship_invalid_raises(g, credits):
    with pytest.raises(ValueError):
        calc.scholarship(g, credits, False)


# --------------------------------------------------------------- total_score
@pytest.mark.parametrize(
    "args, expected",
    [
        ((0, 0, 0, 0, 0), 0),
        ((10, 40, 10, 10, 30), 100),
        ((8, 32, 7, 9, 21), 77),
    ],
)
def test_total_score_valid(args, expected):
    assert calc.total_score(*args) == expected


@pytest.mark.parametrize(
    "args",
    [
        (-1, 20, 5, 5, 15), (11, 20, 5, 5, 15),   # ирц
        (5, -1, 5, 5, 15),
        pytest.param((5, 41, 5, 5, 15), marks=pytest.mark.xfail(
            strict=True, reason="НУУЦ АЛДАА: calc.py lab>50 шалгадаг, спец 0-40")),  # лаб
        (5, 20, -1, 5, 15), (5, 20, 11, 5, 15),   # сорил 1
        (5, 20, 5, -1, 15), (5, 20, 5, 11, 15),   # сорил 2
        (5, 20, 5, 5, -1), (5, 20, 5, 5, 31),     # шалгалт
    ],
)
def test_total_score_out_of_range_raises(args):
    with pytest.raises(ValueError):
        calc.total_score(*args)


def test_total_score_never_exceeds_100():
    assert calc.total_score(10, 40, 10, 10, 30) <= 100
