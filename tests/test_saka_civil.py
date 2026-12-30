"""Indian National Calendar (Saka civil), and how it differs from Shaka Samvat."""

from __future__ import annotations

from datetime import date, timedelta

import pytest

from odia_panji import (
    MAX_SUPPORTED_YEAR,
    OdiaCalendarError,
    SakaCivilDate,
    english_date_from_saka_civil,
    is_saka_civil_leap_year,
    saka_civil_date,
    saka_civil_month_lengths,
    saka_civil_new_year,
)
from odia_panji.constants import SAKA_CIVIL_MONTHS

from .helpers import daterange

# ---------------------------------------------------------------------------
# English -> Saka civil
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("raw", "year", "month", "day"),
    [
        ("22-03-1957", 1879, "Chaitra", 1),  # calendar adopted
        ("15-08-1947", 1869, "Sravana", 24),
        ("26-01-1950", 1871, "Magha", 6),
        ("23-09-2026", 1948, "Asvina", 1),
        ("07-10-2026", 1948, "Asvina", 15),
        ("21-03-2026", 1947, "Phalguna", 30),
        ("22-03-2026", 1948, "Chaitra", 1),
        ("31-12-2026", 1948, "Pausa", 10),
        ("01-01-2027", 1948, "Pausa", 11),
        ("20-03-2024", 1945, "Phalguna", 30),
        ("21-03-2024", 1946, "Chaitra", 1),  # leap year: starts 21 March
        ("20-04-2024", 1946, "Chaitra", 31),  # leap year: Chaitra has 31 days
        ("21-04-2024", 1946, "Vaisakha", 1),
        ("29-02-2024", 1945, "Phalguna", 10),
    ],
)
def test_known_dates(raw: str, year: int, month: str, day: int) -> None:
    result = saka_civil_date(raw)
    assert (result.year, result.month, result.day) == (year, month, day)
    assert result.month_number == SAKA_CIVIL_MONTHS.index(month) + 1


def test_month_starts_in_a_common_year() -> None:
    starts = [
        date(2026, 3, 22),
        date(2026, 4, 21),
        date(2026, 5, 22),
        date(2026, 6, 22),
        date(2026, 7, 23),
        date(2026, 8, 23),
        date(2026, 9, 23),
        date(2026, 10, 23),
        date(2026, 11, 22),
        date(2026, 12, 22),
        date(2027, 1, 21),
        date(2027, 2, 20),
    ]
    for number, start in enumerate(starts, 1):
        assert saka_civil_date(start) == SakaCivilDate(
            1948, SAKA_CIVIL_MONTHS[number - 1], number, 1
        )


@pytest.mark.parametrize(
    ("year", "expected"),
    [
        (2023, date(2023, 3, 22)),
        (2024, date(2024, 3, 21)),
        (2026, date(2026, 3, 22)),
        (2000, date(2000, 3, 21)),
        (1900, date(1900, 3, 22)),
    ],
)
def test_new_year(year: int, expected: date) -> None:
    assert saka_civil_new_year(year) == expected


@pytest.mark.parametrize(
    ("saka_year", "leap"), [(1946, True), (1947, False), (1922, True), (1822, False)]
)
def test_leap_years_follow_gregorian_year_plus_78(saka_year: int, leap: bool) -> None:
    assert is_saka_civil_leap_year(saka_year) is leap
    assert sum(saka_civil_month_lengths(saka_year)) == (366 if leap else 365)
    assert saka_civil_month_lengths(saka_year)[0] == (31 if leap else 30)


def test_day_count_is_continuous() -> None:
    previous = saka_civil_date(date(2022, 1, 1))
    for day in daterange(date(2022, 1, 2), date(2029, 12, 31)):
        current = saka_civil_date(day)
        if current.month == previous.month:
            assert current.day == previous.day + 1
        else:
            assert current.day == 1
            assert (
                previous.day
                == saka_civil_month_lengths(previous.year)[previous.month_number - 1]
            )
            assert current.month_number == previous.month_number % 12 + 1
            if current.month_number == 1:
                assert current.year == previous.year + 1
        previous = current


# ---------------------------------------------------------------------------
# Saka civil -> English
# ---------------------------------------------------------------------------


def test_reverse_known_dates() -> None:
    assert english_date_from_saka_civil(1948, "Asvina", 15) == date(2026, 10, 7)
    assert english_date_from_saka_civil(1869, "Sravana", 24) == date(1947, 8, 15)
    assert english_date_from_saka_civil(1946, "Chaitra", 31) == date(2024, 4, 20)


def test_reverse_accepts_month_number_and_any_case() -> None:
    expected = date(2026, 10, 7)
    assert english_date_from_saka_civil(1948, 7, 15) == expected
    assert english_date_from_saka_civil(1948, "aSVINA", 15) == expected


def test_round_trip_every_day() -> None:
    for day in daterange(date(2019, 1, 1), date(2030, 12, 31)):
        civil = saka_civil_date(day)
        assert english_date_from_saka_civil(civil.year, civil.month, civil.day) == day


@pytest.mark.parametrize(
    "day", [date(1, 1, 1), date(1, 3, 21), date(MAX_SUPPORTED_YEAR, 12, 31)]
)
def test_round_trip_at_range_limits(day: date) -> None:
    civil = saka_civil_date(day)
    assert (
        english_date_from_saka_civil(civil.year, civil.month_number, civil.day) == day
    )


@pytest.mark.parametrize(
    ("args", "message"),
    [
        ((1948, "Chaitra", 31), "has 30 days"),  # common year
        ((1948, "Asvina", 0), "has 30 days"),
        ((1948, 13, 1), "month must be 1-12"),
        ((1948, "Aswina", 1), "unknown Saka civil month"),
        ((1948, True, 1), "month must be an int"),
        ((99999, "Chaitra", 1), "outside the supported range"),
        ((-78, "Chaitra", 1), "outside the supported range"),  # would be 0 CE
    ],
)
def test_invalid_reverse_queries(args: tuple, message: str) -> None:
    with pytest.raises(OdiaCalendarError, match=message):
        english_date_from_saka_civil(*args)


# ---------------------------------------------------------------------------
# Saka civil vs. Shaka Samvat (panchang) and convert()
# ---------------------------------------------------------------------------


def test_differs_from_lunisolar_shaka_samvat() -> None:
    """Pratipada 2026 is 19 March, before 1 Chaitra (22 March): years differ."""
    from odia_panji import shaka_year

    assert shaka_year("19-03-2026") == 1948
    assert saka_civil_date("19-03-2026") == SakaCivilDate(1947, "Phalguna", 12, 28)
    # Pratipada 2027 is 7 April, after 1 Chaitra (22 March): years differ again.
    assert shaka_year("01-04-2027") == 1948
    assert saka_civil_date("01-04-2027").year == 1949


def test_convert_includes_saka_civil() -> None:
    from odia_panji import convert

    result = convert("07-10-2026")
    assert result["saka_civil_year"] == 1948
    assert result["saka_civil_month"] == "Asvina"
    assert result["saka_civil_day"] == 15
