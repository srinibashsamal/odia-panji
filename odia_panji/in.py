"""Odia Panji: convert between Gregorian dates and the Odia calendar.

Quick start::

    >>> from odia_panji import convert, to_english
    >>> convert("23-09-2026")["utkalabda"]
    1434
    >>> to_english("Kanya", 21, utkalabda=1434)
    datetime.date(2026, 10, 7)

Everything listed in ``__all__`` is importable directly from
``odia_panji``; the submodules remain available for less common helpers.
"""

from __future__ import annotations

from .anka import anka_from_index, index_from_anka, is_valid_anka
from .anka_to_english import (
    anka_year_span,
    english_date_from_anka_lunar,
    english_date_from_anka_solar,
)
from .calendar_types import (
    DateLike,
    HistoricalStyle,
    LunarDate,
    OdiaCalendarError,
    OdiaConversion,
    Reign,
    SakaCivilDate,
    SolarDate,
)
from .constants import (
    CHAITRA_OVERRIDES,
    GAJAPATI_REIGNS,
    MAX_SUPPORTED_YEAR,
    MIN_SUPPORTED_YEAR,
    SUNIA_OVERRIDES,
)
from .formatting import format_historical, format_odia_date
from .odia_calendar import (
    anka_index,
    anka_year,
    convert,
    english_to_odia,
    gajapati_accession,
    gajapati_reign,
    lunar_date,
    odia_solar_date,
    odia_year_start,
    shaka_new_year,
    shaka_year,
    sunia_date,
    to_odia_numerals,
    utkalabda_year,
    years_since_accession,
)
from .odia_to_english import english_date_from_lunar, english_date_from_solar
from .reverse import to_english
from .saka_civil import (
    english_date_from_saka_civil,
    is_saka_civil_leap_year,
    saka_civil_date,
    saka_civil_month_lengths,
    saka_civil_new_year,
)
from .validation import parse_date

__version__ = "0.4.0"

__all__ = [
    "__version__",
    # Types and errors
    "DateLike",
    "HistoricalStyle",
    "LunarDate",
    "OdiaCalendarError",
    "OdiaConversion",
    "Reign",
    "SakaCivilDate",
    "SolarDate",
    # Configuration tables
    "CHAITRA_OVERRIDES",
    "GAJAPATI_REIGNS",
    "MAX_SUPPORTED_YEAR",
    "MIN_SUPPORTED_YEAR",
    "SUNIA_OVERRIDES",
    # English -> Odia
    "convert",
    "english_to_odia",
    "utkalabda_year",
    "shaka_year",
    "anka_year",
    "anka_index",
    "years_since_accession",
    "lunar_date",
    "odia_solar_date",
    "odia_year_start",
    "sunia_date",
    "shaka_new_year",
    "gajapati_reign",
    "gajapati_accession",
    "to_odia_numerals",
    "parse_date",
    # Formatting
    "format_odia_date",
    "format_historical",
    # Odia -> English
    "to_english",
    "english_date_from_solar",
    "english_date_from_lunar",
    "english_date_from_anka_solar",
    "english_date_from_anka_lunar",
    "anka_year_span",
    # Anka numbering
    "is_valid_anka",
    "anka_from_index",
    "index_from_anka",
    # Indian National Calendar (Saka civil)
    "saka_civil_date",
    "saka_civil_new_year",
    "is_saka_civil_leap_year",
    "saka_civil_month_lengths",
    "english_date_from_saka_civil",
]
