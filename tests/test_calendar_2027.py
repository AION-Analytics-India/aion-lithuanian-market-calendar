"""2027 Nasdaq Baltic closures, from the published trading-holiday table read 26 December 2026.

Expected values come from that table (review record ingest/sources/nasdaq_baltic_2027.json in
aion-market-calendar-data), not from the package data.
"""
from datetime import date, datetime, timezone

import pytest

import aion_lithuanian_market_calendar as lt
from aion_lithuanian_market_calendar import store

NASDAQ_2027 = {
    "XRIS": ["2027-01-01", "2027-03-26", "2027-03-29", "2027-05-04", "2027-05-06", "2027-06-23", "2027-06-24",
             "2027-11-18", "2027-12-24", "2027-12-31"],
    "XTAL": ["2027-01-01", "2027-02-24", "2027-03-26", "2027-03-29", "2027-05-06", "2027-06-23", "2027-06-24",
             "2027-08-20", "2027-12-24", "2027-12-31"],
    "XVIL": ["2027-01-01", "2027-02-16", "2027-03-11", "2027-03-26", "2027-03-29", "2027-05-06", "2027-06-24",
             "2027-07-06", "2027-11-01", "2027-12-24", "2027-12-31"],
}


@pytest.fixture(autouse=True)
def offline(monkeypatch, tmp_path):
    monkeypatch.setenv("AION_LT_CALENDAR_OFFLINE", "1")
    monkeypatch.setattr(store, "CACHE_DIR", tmp_path)


@pytest.mark.parametrize("venue", sorted(NASDAQ_2027))
def test_each_venue_closes_on_its_published_days(venue):
    for day in NASDAQ_2027[venue]:
        assert lt.is_trading_day(date.fromisoformat(day), venue=venue) is False, (venue, day)


@pytest.mark.parametrize("venue", sorted(NASDAQ_2027))
def test_every_other_weekday_trades(venue):
    closed = set(NASDAQ_2027[venue]); day = date(2027, 1, 1)
    while day.year == 2027:
        if day.weekday() < 5 and day.isoformat() not in closed:
            assert lt.is_trading_day(day, venue=venue) is True, (venue, day)
        day = date.fromordinal(day.toordinal() + 1)


def test_national_holidays_stay_with_their_own_venue():
    assert lt.is_trading_day(date(2027, 2, 16), venue="XRIS") is True    # Lithuanian Independence Day
    assert lt.is_trading_day(date(2027, 2, 24), venue="XVIL") is True    # Estonian Independence Day
    assert lt.is_trading_day(date(2027, 11, 18), venue="XTAL") is True   # Latvian Independence Day


def test_new_years_eve_is_a_full_closure_not_an_early_close():
    for venue in NASDAQ_2027:
        assert lt.is_trading_day(date(2027, 12, 31), venue=venue) is False
        assert store.half_day_close(date(2027, 12, 31), venue) is None


def test_public_holidays_are_separate_from_exchange_closures():
    # 2 November 2027 is a Lithuanian public holiday (Labour Code); the published Nasdaq table does not close Vilnius.
    assert lt.is_public_holiday(date(2027, 11, 2)) is True
    assert lt.is_trading_day(date(2027, 11, 2), venue="XVIL") is True
    # Good Friday closes the exchanges but is not a Lithuanian public holiday.
    assert lt.is_public_holiday(date(2027, 3, 26)) is False


@pytest.mark.parametrize("venue", sorted(NASDAQ_2027))
def test_checked_bounds_accept_the_reviewed_2027_data(venue):
    assert lt.checked_session_bounds_utc(date(2027, 1, 4), venue) is not None
    assert lt.checked_session_bounds_utc(date(2027, 12, 31), venue) is None


def test_checked_bounds_refuse_an_unreviewed_venue_year():
    with pytest.raises(ValueError):
        lt.checked_session_bounds_utc(date(2027, 1, 4), "XSTO")
