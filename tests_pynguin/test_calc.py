#  This file was automatically generated using Pynguin.

import pytest
import sys
import calc

calc_ = sys.modules["calc"]


def test_0():
    var_0 = 8.681628332147131
    var_81 = calc_.total_score(att=0, lab=False, quiz1=var_0, quiz2=var_0, exam=var_0)
    assert var_81 == pytest.approx(26.044884996441393, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.gpa(scores=None)


def test_1():
    var_39 = calc_.gpa(scores={True})
    assert var_39 == pytest.approx(0.0, abs=0.01, rel=0.01)


def test_2():
    var_0 = 0.7160453302290541
    var_1 = calc_.total_score(att=0, lab=False, quiz1=var_0, quiz2=var_0, exam=var_0)
    assert var_1 == pytest.approx(2.1481359906871624, abs=0.01, rel=0.01)


def test_3():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"\xd9!\xe9")


def test_4():
    var_0 = calc_.scholarship(
        gpa_val=2,
        credits=4137.04,
        has_violation=b"\x92\xdb}GS\x8a5\x9c}\x8ag\x7f\x06\xb7\xf5\x06",
    )
    assert var_0 == 0
    var_24 = calc_.scholarship(gpa_val=var_0, credits=var_0, has_violation=())
    assert var_24 == 0


def test_5():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"Vc\x95&\xeb\xc6\xb5SYu'")


def test_6():
    with pytest.raises(ValueError):
        calc_.gpa(scores={-2873, -1})


def test_7():
    var_0 = 52.386776435004876
    with pytest.raises(ValueError):
        calc_.total_score(att=0, lab=False, quiz1=var_0, quiz2=var_0, exam=var_0)


def test_8():
    var_0 = 9.647382187017712
    var_124 = 3
    var_125 = calc_.scholarship(gpa_val=var_124, credits=var_0, has_violation=None)
    assert var_125 == 50
    var_126 = calc_.total_score(att=0, lab=False, quiz1=var_0, quiz2=var_0, exam=var_0)
    assert var_126 == pytest.approx(28.942146561053136, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_125,
            lab=complex(1254.0149, -751.5418),
            quiz1={},
            quiz2="Wo\r\x0blT:Wa~Yfp6,2N",
            exam=complex(-1254.5207, 1430.3198),
        )


def test_9():
    var_0 = 0.3893986140406387
    var_90 = calc_.total_score(att=0, lab=False, quiz1=var_0, quiz2=var_0, exam=var_0)
    assert var_90 == pytest.approx(1.168195842121916, abs=0.01, rel=0.01)
    var_98 = calc_.scholarship(gpa_val=var_90, credits=var_0, has_violation=None)
    assert var_98 == 0
    var_99 = bool
    with pytest.raises(ValueError):
        calc_.total_score(att=-1167.18, lab=var_99, quiz1=var_90, quiz2=var_99, exam="")


def test_10():
    var_0 = 8.71434555225384
    var_107 = calc_.total_score(att=0, lab=False, quiz1=var_0, quiz2=var_0, exam=var_0)
    assert var_107 == pytest.approx(26.143036656761524, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=var_107, credits=var_0, has_violation=None)


def test_11():
    var_0 = -1286.74
    with pytest.raises(ValueError):
        calc_.total_score(att=0, lab=False, quiz1=var_0, quiz2=var_0, exam=var_0)


def test_12():
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=-1480, credits=b"\x039\xac/P", has_violation=())


def test_13():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"\x1eTJ\n\xc7\x87oH\xe3\x8aZ\xb5\n\x809\x93\xde\x12")


@pytest.mark.xfail(strict=True)
def test_14():
    var_0 = calc_.scholarship(
        gpa_val=True, credits=30, has_violation=[False, '0w"BK[B64K\rT"\ntw\x0c']
    )
    assert var_0 == 0
    var_41 = calc_.gpa(scores=(60,))
    assert var_41 == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_42 = lambda *args, **kwargs: 552
    calc_.letter_grade(score=var_42)


def test_15():
    var_0 = 4.495876448676056
    with pytest.raises(ValueError):
        calc_.total_score(att=var_0, lab=-1809, quiz1=var_0, quiz2=var_0, exam=object)


def test_16():
    var_0 = 813
    with pytest.raises(ValueError):
        calc_.total_score(
            att=False, lab=var_0, quiz1=b"A\x03\xfd\x11", quiz2=(), exam=bool
        )


def test_17():
    var_0 = calc_.scholarship(
        gpa_val=2,
        credits=4137.04,
        has_violation=b"\x92\xdb}GS\x8a5\x9c}\x8ag\x7f\x06\xb7\xf5\x06",
    )
    assert var_0 == 0
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=var_0, credits=-1, has_violation={"A": True})


def test_18():
    var_0 = 9.647382187017712
    var_124 = 4
    var_125 = calc_.scholarship(gpa_val=var_124, credits=var_0, has_violation=None)
    assert var_125 == 50
    var_126 = calc_.total_score(att=0, lab=False, quiz1=var_0, quiz2=var_0, exam=var_0)
    assert var_126 == pytest.approx(28.942146561053136, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_125,
            lab=complex(1254.0149, -751.5418),
            quiz1={},
            quiz2="Wo\r\x0blT:Wa~Yfp6,2N",
            exam=complex(-1254.5207, 1430.3198),
        )


def test_19():
    var_0 = 0.3893986140406387
    var_112 = 3
    var_113 = calc_.scholarship(gpa_val=var_112, credits=var_0, has_violation=None)
    assert var_113 == 50


def test_20():
    var_0 = 8.681628332147131
    with pytest.raises(ValueError):
        calc_.total_score(att=False, lab=var_0, quiz1=var_0, quiz2=-1046.34, exam=var_0)


def test_21():
    var_0 = False
    with pytest.raises(ValueError):
        calc_.total_score(att=var_0, lab=var_0, quiz1=var_0, quiz2=2056, exam=var_0)


def test_22():
    var_0 = 14.999999999999998
    var_124 = 4
    var_125 = calc_.scholarship(gpa_val=var_124, credits=var_0, has_violation=None)
    assert var_125 == 70
    with pytest.raises(ValueError):
        calc_.total_score(att=0, lab=False, quiz1=var_0, quiz2=var_0, exam=var_0)


def test_23():
    var_0 = 9.647382187017712
    with pytest.raises(ValueError):
        calc_.total_score(att=var_0, lab=var_0, quiz1=var_0, quiz2=var_0, exam=463)


@pytest.mark.xfail(strict=True)
def test_24():
    var_0 = 31.76681035272128
    var_124 = 4
    var_125 = calc_.scholarship(gpa_val=var_124, credits=var_0, has_violation=None)
    assert var_125 == 100
    calc_.total_score(
        att=calc_.scholarship,
        lab=(),
        quiz1=var_124,
        quiz2=calc_.scholarship,
        exam=float,
    )
