"""Indian National Calendar (Saka civil calendar).

The civil calendar adopted by the Government of India from 22 March 1957
(1 Chaitra 1879 Saka).  It is a fixed solar calendar locked to the
Gregorian one: pure arithmetic, no astronomy and no observer location.

It is **not** the Shaka Samvat of the traditional panchang, which
:func:`~odia_panji.odia_calendar.shaka_year` computes.  That one is
lunisolar: its year begins on Chaitra Shukla Pratipada, a lunar date
(between mid-March and mid-April), and its months are lunar months.

======================  ===============================  =========================
                        Saka civil (this module)         Shaka Samvat (panchang)
======================  ===============================  =========================
Year starts on          1 Chaitra = 22 March             Chaitra Shukla Pratipada
                        (21 March in a leap year)        (moves every year)
Months                  fixed: 30 or 31 days             lunar, with adhika months
Day                     day of month (1-31)              tithi
Year number             CE - 78 (from 1 Chaitra)         CE - 78 (from Pratipada)
======================  ===============================  =========================

Both use the same era (CE - 78), so the year numbers agree except between
the two new-year days; the months and days are on different systems.
For example, 19-03-2026 is Shakabda 1948 (Pratipada has passed) but
28 Phalguna 1947 Saka in the civil calendar (1 Chaitra is 22 March).

Rules
-----
* Saka year = CE year - 78 on or after 1 Chaitra, CE year - 79 before it.
* 1 Chaitra falls on 22 March, or 21 March in a Gregorian leap year.
* A Saka year is a leap year when Saka + 78 is a Gregorian leap year;
  Chaitra then has 31 days instead of 30.
* Vaisakha to Bhadra have 31 days; Asvina to Phalguna have 30.

Dates before 1957 are computed proleptically with the same rules.

Public functions
----------------
    is_saka_civil_leap_year, saka_civil_month_lengths, saka_civil_new_year,
    saka_civil_date, english_date_from_saka_civil
"""

from __future__ import annotations

import calendar
from datetime import date
from typing import Tuple, Union

from .calendar_types import DateLike, OdiaCalendarError, SakaCivilDate
from .constants import (
    MAX_SUPPORTED_YEAR,
    MIN_SUPPORTED_YEAR,
    SAKA_CIVIL_LEAP_MONTH_DAYS,
    SAKA_CIVIL_LEAP_NEW_YEAR,
    SAKA_CIVIL_MONTH_DAYS,
    SAKA_CIVIL_MONTHS,
    SAKA_CIVIL_NEW_YEAR,
    SHAKA_EPOCH,
)
from .validation import (
    lookup_name,
    validate_int,
    validate_supported_date,
    validate_year,
)

__all__ = [
    "is_saka_civil_leap_year",
    "saka_civil_month_lengths",
    "saka_civil_new_year",
    "saka_civil_date",
    "english_date_from_saka_civil",
]

_MONTH_BY_NAME = {name.lower(): name for name in SAKA_CIVIL_MONTHS}

# Saka years whose days all fall inside the supported Gregorian range:
# 1-1-1 CE lies in Saka -78 and 31-12-6782 CE in Saka 6704.
_MIN_SAKA_YEAR = MIN_SUPPORTED_YEAR - SHAKA_EPOCH - 1
_MAX_SAKA_YEAR = MAX_SUPPORTED_YEAR - SHAKA_EPOCH

_FIRST_SUPPORTED_ORDINAL = date(MIN_SUPPORTED_YEAR, 1, 1).toordinal()
_LAST_SUPPORTED_ORDINAL = date(MAX_SUPPORTED_YEAR, 12, 31).toordinal()


# --------------------------------------------------------------------------
# Year structure
# --------------------------------------------------------------------------


def is_saka_civil_leap_year(saka_year: int) -> bool:
    """Return whether a Saka civil year is a leap year (Chaitra has 31 days).

    Examples:
        >>> is_saka_civil_leap_year(1946)  # 1946 + 78 = 2024
        True
        >>> is_saka_civil_leap_year(1948)  # 1948 + 78 = 2026
        False
    """
    validate_int(saka_year, "saka_year")
    return calendar.isleap(saka_year + SHAKA_EPOCH)


def saka_civil_month_lengths(saka_year: int) -> Tuple[int, ...]:
    """Return the 12 month lengths of a Saka civil year, Chaitra first."""
    if is_saka_civil_leap_year(saka_year):
        return SAKA_CIVIL_LEAP_MONTH_DAYS
    return SAKA_CIVIL_MONTH_DAYS


def _new_year_in(gregorian_year: int) -> date:
    """1 Chaitra falling in ``gregorian_year`` (no range check)."""
    month, day = (
        SAKA_CIVIL_LEAP_NEW_YEAR
        if calendar.isleap(gregorian_year)
        else SAKA_CIVIL_NEW_YEAR
    )
    return date(gregorian_year, month, day)


def saka_civil_new_year(year: int) -> date:
    """Return the Gregorian date of 1 Chaitra (Saka civil new year) in ``year``.

    Args:
        year (int): Gregorian year. The Saka year starting that day is
            ``year - 78``.

    Raises:
        OdiaCalendarError: if ``year`` is outside the supported range.

    Examples:
        >>> saka_civil_new_year(2026)
        datetime.date(2026, 3, 22)
        >>> saka_civil_new_year(2024)  # Gregorian leap year
        datetime.date(2024, 3, 21)
    """
    validate_year(year)
    return _new_year_in(year)


# --------------------------------------------------------------------------
# English -> Saka civil
# --------------------------------------------------------------------------


def saka_civil_date(date_like: DateLike) -> SakaCivilDate:
    """Return the Indian National Calendar (Saka civil) date for an English date.

    Args:
        date_like (DateLike): ``"dd-mm-yyyy"``, ``date`` or ``datetime``.

    Returns:
        SakaCivilDate: ``(year, month, month_number, day)``.

    Raises:
        OdiaCalendarError: if the date cannot be parsed or is unsupported.

    Examples:
        >>> saka_civil_date("22-03-1957")  # adoption of the calendar
        SakaCivilDate(year=1879, month='Chaitra', month_number=1, day=1)
        >>> saka_civil_date("07-10-2026")
        SakaCivilDate(year=1948, month='Asvina', month_number=7, day=15)
    """
    parsed = validate_supported_date(date_like)
    new_year = _new_year_in(parsed.year)
    if parsed >= new_year:
        saka_year = parsed.year - SHAKA_EPOCH
        day_of_year = (parsed - new_year).days
    else:
        saka_year = parsed.year - SHAKA_EPOCH - 1
        # Count back from the coming 1 Chaitra rather than forward from the
        # previous one, which for early dates in 1 CE would lie in year 0.
        day_of_year = (
            sum(saka_civil_month_lengths(saka_year)) - (new_year - parsed).days
        )

    for month_index, length in enumerate(saka_civil_month_lengths(saka_year)):
        if day_of_year < length:
            return SakaCivilDate(
                saka_year,
                SAKA_CIVIL_MONTHS[month_index],
                month_index + 1,
                day_of_year + 1,
            )
        day_of_year -= length
    raise AssertionError(
        "unreachable: day_of_year exceeds the year length"
    )  # pragma: no cover


# --------------------------------------------------------------------------
# Saka civil -> English
# --------------------------------------------------------------------------


def _month_index(month: Union[str, int]) -> int:
    """Return the 0-based index of a month given by name or number 1-12."""
    if isinstance(month, str):
        return SAKA_CIVIL_MONTHS.index(
            lookup_name(month, _MONTH_BY_NAME, "Saka civil month")
        )
    validate_int(month, "month")
    if not 1 <= month <= len(SAKA_CIVIL_MONTHS):
        raise OdiaCalendarError(f"month must be 1-12, got {month}")
    return month - 1


def english_date_from_saka_civil(
    saka_year: int, month: Union[str, int], day: int
) -> date:
    """Return the English date of an Indian National Calendar (Saka civil) date.

    Args:
        saka_year (int): Saka civil year.
        month (str | int): Month name (e.g. ``"Asvina"``, case-insensitive)
            or number, 1 = Chaitra to 12 = Phalguna.
        day (int): Day of the month.

    Returns:
        date: The matching English date. Unlike the panchang conversions
        this is always exact and unique.

    Raises:
        OdiaCalendarError: for an unknown month, a day outside that month's
            length, or a date outside the supported range.

    Examples:
        >>> english_date_from_saka_civil(1948, "Asvina", 15)
        datetime.date(2026, 10, 7)
        >>> english_date_from_saka_civil(1869, 5, 24)  # Sravana
        datetime.date(1947, 8, 15)
    """
    validate_int(saka_year, "saka_year")
    if not _MIN_SAKA_YEAR <= saka_year <= _MAX_SAKA_YEAR:
        raise OdiaCalendarError(
            f"Saka year {saka_year} is outside the supported range "
            f"{_MIN_SAKA_YEAR}-{_MAX_SAKA_YEAR}"
        )
    month_index = _month_index(month)
    validate_int(day, "day")
    lengths = saka_civil_month_lengths(saka_year)
    if not 1 <= day <= lengths[month_index]:
        raise OdiaCalendarError(
            f"{SAKA_CIVIL_MONTHS[month_index]} {saka_year} has "
            f"{lengths[month_index]} days, got day {day}"
        )

    day_of_year = sum(lengths[:month_index]) + day - 1
    # Count back from the next 1 Chaitra so that no date in year 0 is built.
    next_new_year = _new_year_in(saka_year + SHAKA_EPOCH + 1)
    ordinal = next_new_year.toordinal() - (sum(lengths) - day_of_year)
    if not _FIRST_SUPPORTED_ORDINAL <= ordinal <= _LAST_SUPPORTED_ORDINAL:
        raise OdiaCalendarError(
            f"{day} {SAKA_CIVIL_MONTHS[month_index]} {saka_year} Saka falls outside "
            f"the supported range {MIN_SUPPORTED_YEAR}-{MAX_SUPPORTED_YEAR} CE"
        )
    return date.fromordinal(ordinal)
