from src.extract.rules import parse_amount, find_total, find_date


def test_parse_amount():
    assert parse_amount("Rp 25.000,00") == 25000
    assert parse_amount("1,591,600") == 1591600
    assert parse_amount("40,000.") == 40000


def test_find_total():
    text = "Nasi Goreng 35.000\nSUB TOTAL 35.000\nPPN 3.500\nTOTAL 38.500\nTunai 50.000"
    assert find_total(text) == 38500


def test_find_total_next_line():
    assert find_total("GRAND TOTAL\nRp 120.000") == 120000


def test_find_date():
    assert find_date("Tgl 05/12/2026 10:20") == "2026-12-05"