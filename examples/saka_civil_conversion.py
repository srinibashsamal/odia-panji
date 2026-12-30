"""Indian National Calendar (Saka civil) conversions in both directions.

Run:  python examples/saka_civil_conversion.py
"""

from odia_panji import (
    convert,
    english_date_from_saka_civil,
    is_saka_civil_leap_year,
    saka_civil_date,
    saka_civil_new_year,
)

# English -> Saka civil
print(
    saka_civil_date("07-10-2026")
)  # SakaCivilDate(year=1948, month='Asvina', month_number=7, day=15)

# Saka civil -> English (month by name or number)
print(english_date_from_saka_civil(1948, "Asvina", 15))  # 2026-10-07
print(english_date_from_saka_civil(1869, 5, 24))  # 1947-08-15

# 1 Chaitra: 22 March, or 21 March in a Gregorian leap year
print(saka_civil_new_year(2026), saka_civil_new_year(2024))  # 2026-03-22 2024-03-21
print(is_saka_civil_leap_year(1946))  # True (1946 + 78 = 2024)

# Not the same as the panchang's Shaka Samvat (lunisolar, starts at Pratipada)
result = convert("19-03-2026")
print("Shakabda (panchang):", result["shakabda"])  # 1948
print(
    "Saka civil         :",
    result["saka_civil_day"],
    result["saka_civil_month"],
    result["saka_civil_year"],
)  # 28 Phalguna 1947
