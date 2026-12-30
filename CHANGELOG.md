# Changelog

All notable changes to this project are documented here.
The project follows [Semantic Versioning](https://semver.org/):
`MAJOR.MINOR.PATCH`. Until 1.0.0, minor releases may change the public API.

## [Unreleased]

## [0.4.1] - 2026-12-30

### Fixed

- `OdiaConversion` was defined twice; the single definition now includes the
  `weekday` and `bara` keys that `convert()` already returned.

## [0.4.0] - 2026-10-14

### Added

- Indian National Calendar (Saka civil) support in the new `saka_civil` module:
  `saka_civil_date()`, `english_date_from_saka_civil()`, `saka_civil_new_year()`,
  `is_saka_civil_leap_year()` and `saka_civil_month_lengths()`.
- `SakaCivilDate` result type and `SAKA_CIVIL_*` constants.
- `convert()` now returns `saka_civil_year`, `saka_civil_month` and `saka_civil_day`.
- Tests, an example script (`examples/saka_civil_conversion.py`) and a README section.

### Changed

- `shaka_year()` docstring and README now state that Shakabda is the lunisolar
  Shaka Samvat of the panji, distinct from the Saka civil calendar.

## [0.3.2] - 2026-10-14

### Changed

- nothing.

## [0.3.1] - 2026-10-14

### Changed

- `format_historical()` now includes the day of the week in every style: the English name before the Gregorian date and the Odia bara before the Odia date. Pass `include_day=False` for the previous output.

## [0.3.0] - 2026-10-14

### Added

- `convert()` now returns `weekday` (e.g. "Sunday") and `bara` (Odia day name, e.g. "Rabibara").

## [0.2.1] - 2026-10-11

### Changed

- README updated for `to_english()` and `format_historical()`.

## [0.2.0] - 2026-10-11

### Added

- `to_english()`: single entry point for Odia -> English, the reverse of
  `convert()`. Accepts an Utkalabda or Anka year with a solar or lunar date.
- `format_historical()`: scholar-friendly formatter for historical and
  archival use, with four output styles (`full`, `compact`, `lunar`, `solar`).
- `HistoricalStyle` type for the `style` argument of `format_historical()`.

### Changed

- `format_odia_date` moved to `odia_panji.formatting`; import it from
  `odia_panji` directly.

## [0.1.0] - 2026-10-10

### Added

- Installable `odia_panji` package with `pyproject.toml`.
- Public API re-exported from the package root (`from odia_panji import convert`).
- `english_to_odia()` alias of `convert()`.
- `odia-panji` command and `python -m odia_panji` (replaces `call.py`).
- `py.typed` marker, so type checkers use the library's annotations.
- Test suite under `tests/` and docstring examples run by pytest.
- `examples/` folder and GitHub Actions CI.

### Changed

- Modules moved into the `odia_panji/` package and use relative imports.
- Demo `_main()` blocks removed from library modules; use the CLI instead.
- Minimum Python version is now 3.9.
