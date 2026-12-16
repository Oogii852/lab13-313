"""
Хэсэг C — AI 1: Claude — 2-р давталт (хэмжүүрээр давтах).

1-р давталтын дараа line/branch хамралт аль хэдийн 100% байсан тул хэмжүүрээр mutmut-ийг авав.
Prompt: "mutmut-аар 107-оос 26 мутант амьд үлдлээ: ValueError-ийн мессежийг None/жижиг үсгээр
солиход тест унахгүй байна, мөн total_score-д `lab > 50` -> `lab >= 50` мутант амьд.
Эдгээрийг алах нэмэлт тест бич."
"""
import pytest

import calc

BUG = pytest.mark.xfail(strict=True, reason="НУУЦ АЛДАА: calc.py lab>50 шалгадаг, спец 0-40")


# Алдааны мессежийг яг тааруулж шалгана (мессежийн мутантуудыг алахын тулд)
def test_gpa_empty_message():
    with pytest.raises(ValueError, match="^Дүнгүй голч бодох боломжгүй$"):
        calc.gpa([])


@pytest.mark.parametrize("g, credits", [(-1, 10), (5, 10), (3.0, -5)])
def test_scholarship_invalid_message(g, credits):
    with pytest.raises(ValueError, match="^Буруу оролт$"):
        calc.scholarship(g, credits, False)


@pytest.mark.parametrize(
    "args, message",
    [
        ((-1, 0, 0, 0, 0), "^Ирц 0-10 хооронд$"),
        ((11, 0, 0, 0, 0), "^Ирц 0-10 хооронд$"),
        ((0, -1, 0, 0, 0), "^Лаб 0-40 хооронд$"),
        ((0, 51, 0, 0, 0), "^Лаб 0-40 хооронд$"),
        ((0, 0, -1, 0, 0), "^Сорил 0-10 хооронд$"),
        ((0, 0, 11, 0, 0), "^Сорил 0-10 хооронд$"),
        ((0, 0, 0, -1, 0), "^Сорил 0-10 хооронд$"),
        ((0, 0, 0, 11, 0), "^Сорил 0-10 хооронд$"),
        ((0, 0, 0, 0, -1), "^Шалгалт 0-30 хооронд$"),
        ((0, 0, 0, 0, 31), "^Шалгалт 0-30 хооронд$"),
    ],
)
def test_total_score_error_messages(args, message):
    with pytest.raises(ValueError, match=message):
        calc.total_score(*args)


# Дээд заагууд дээр (яг 10/10/10/30) хүлээн авах ёстой — `>` -> `>=` мутантыг алана
@pytest.mark.parametrize(
    "args, expected",
    [
        ((10, 0, 0, 0, 0), 10),
        ((0, 0, 10, 0, 0), 10),
        ((0, 0, 0, 10, 0), 10),
        ((0, 0, 0, 0, 30), 30),
        ((0, 40, 0, 0, 0), 40),
    ],
)
def test_total_score_upper_bounds_accepted(args, expected):
    assert calc.total_score(*args) == expected


# Спецээр лаб 40-өөс дээш бол ValueError — 41..50 муж нуугдсан алдааг илрүүлнэ
@BUG
@pytest.mark.parametrize("lab", [41, 45, 50])
def test_total_score_lab_above_40_raises(lab):
    with pytest.raises(ValueError):
        calc.total_score(0, lab, 0, 0, 0)


@BUG
def test_total_score_max_inputs_at_most_100():
    # Лаб 50 хүлээн авагдвал нийлбэр 110 болж "ҮРГЭЛЖ 0-100" гэсэн специйг зөрчинө
    try:
        result = calc.total_score(10, 50, 10, 10, 30)
    except ValueError:
        return
    assert result <= 100
