"""Checks of the days the exchange gives no daily record of.

Each computed day is compared with the record it stands in for: the history below is
whole, one record is taken out of it, and the day is computed from the rest.

Run: python3 -m unittest discover -s tests
"""

import json
import os
import shutil
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import pull  # noqa: E402
from test_publish import PRIVATE, series  # noqa: E402

HOUR = 3_600_000
DAY = 24 * HOUR
DAYS = ["2026-03-01", "2026-03-02", "2026-03-03", "2026-03-04"]
D1, D2, D3, D4 = DAYS
CLOSE = {D1: "50000.1", D2: "50500.2", D3: "49000.3", D4: "49500.4"}


def at(day, hour=0):
    return pull.day_to_ms(day) + int(hour * HOUR)


def mark(day):
    return at(day, 24) - 1000


def fill(n, time, side, position_side, qty, price):
    return {"id": n, "time": time, "side": side, "positionSide": position_side,
            "qty": qty, "price": price}


def income(n, time, kind, amount):
    return {"tranId": n, "time": time, "incomeType": kind, "income": amount}


# A long opened on D1, added to and partly closed on D2, with a short opened beside it; the
# short closed on D3; a deposit, funding and commissions in between.
FILLS = [fill(1, at(D1, 5), "BUY", "LONG", "0.100", "50000.0"),
         fill(2, at(D2, 5), "BUY", "LONG", "0.200", "50300.0"),
         fill(3, at(D2, 9), "SELL", "LONG", "0.050", "50600.0"),
         fill(4, at(D2, 11), "SELL", "SHORT", "0.070", "50700.0"),
         fill(5, at(D3, 3), "BUY", "SHORT", "0.070", "50000.0")]
LEDGER = [income(1, at(D1, 5), "COMMISSION", "-1.25000000"),
          income(2, at(D2, 0), "FUNDING_FEE", "-0.33000001"),
          income(3, at(D2, 5), "COMMISSION", "-2.10000000"),
          income(4, at(D2, 9), "REALIZED_PNL", "20.00000000"),
          income(5, at(D2, 10), "TRANSFER", "1000.00000000"),
          income(6, at(D3, 3), "REALIZED_PNL", "49.00000000"),
          income(7, at(D4, 0), "FUNDING_FEE", "0.12345678")]


def whole():
    """The history with the exchange's record of every day."""
    vos, wallet, book = [], pull.Decimal("10000"), {}
    for day in DAYS:
        wallet += sum(pull.Decimal(e["income"]) for e in LEDGER if at(day) <= e["time"] < at(day, 24))
        for t in FILLS:
            if at(day) <= t["time"] < at(day, 24):
                assert pull.apply_fill(book, t)
        price, position, owed = pull.Decimal(CLOSE[day]), [], pull.Decimal(0)
        for side, (size, entry) in book.items():
            if size:
                amount = size if side == "LONG" else -size
                owed += amount * (price - entry)
                position.append({"symbol": "BTCUSDT", "positionAmt": str(amount),
                                 "entryPrice": str(entry), "markPrice": str(price),
                                 "unRealizedProfit": str(amount * (price - entry))})
        vos.append({"type": "futures", "updateTime": mark(day), "data": {
            "assets": [{"asset": "USDT", "walletBalance": str(wallet),
                        "marginBalance": str(wallet + owed)}], "position": position}})
    return {"daily_records_response": json.dumps({"snapshotVos": vos}),
            "income_responses": [json.dumps(LEDGER)], "trade_responses": [json.dumps(FILLS)]}


def without(doc, *days):
    vos = [v for v in json.loads(doc["daily_records_response"])["snapshotVos"]
           if pull.ms_to_day(v["updateTime"]) not in days]
    return dict(doc, daily_records_response=json.dumps({"snapshotVos": vos}))


def candles(*days):
    """The public candle of a day's last minute; its close is the mark price at the day's end."""
    return {d: [at(d, 24) - 60_000, "1", "99999", "1", CLOSE[d]] for d in days}


class FindingThem(unittest.TestCase):

    def test_a_whole_history_misses_nothing(self):
        self.assertEqual(pull.missing_days(whole(), D1, at(D4, 40)), ([], []))

    def test_a_day_between_two_records_is_found(self):
        self.assertEqual(pull.missing_days(without(whole(), D2), D1, at(D4, 40)), ([D2], []))

    def test_a_day_is_not_missed_until_its_record_is_due(self):
        doc = without(whole(), D4)
        self.assertEqual(pull.missing_days(doc, D1, at(D4, 24 + 11.9)), ([], []))
        self.assertEqual(pull.missing_days(doc, D1, at(D4, 24 + 12)), ([], [D4]))

    def test_a_day_before_record_inception_is_not_looked_at(self):
        self.assertEqual(pull.missing_days(without(whole(), D2), D3, at(D4, 40)), ([], []))


class Computing(unittest.TestCase):

    def test_the_computed_day_is_the_one_the_exchange_recorded(self):
        real = pull.daily_records(whole())
        for day in (D2, D3):
            doc = pull.add_computed_records(without(whole(), day), [day], candles(day))
            for got, want in zip(pull.daily_records(doc), real):
                self.assertEqual((got["date"], got["ts"], got["mark"]),
                                 (want["date"], want["ts"], want["mark"]))
                self.assertAlmostEqual(got["wallet"], want["wallet"], places=9)
                self.assertAlmostEqual(got["nav"], want["nav"], places=9)
            self.assertEqual(pull.check_entries(doc)[1], [])

    def test_two_missing_days_in_a_row_are_computed_one_from_the_other(self):
        doc = pull.add_computed_records(without(whole(), D2, D3), [D2, D3], candles(D2, D3))
        for got, want in zip(pull.daily_records(doc), pull.daily_records(whole())):
            self.assertAlmostEqual(got["nav"], want["nav"], places=9)
        self.assertEqual(pull.check_entries(doc)[1], [])

    def test_the_published_series_is_that_of_the_whole_history(self):
        def published(doc):
            records, ledger = pull.daily_records(doc), pull.income_entries(doc)
            at_flow = {m: [m, "50400.0", "50400.0", "50400.0", "50400.0"]
                       for m in pull.flow_minutes(records, ledger, D1)}
            equity, transfers, daily, checks = pull.build(
                records, ledger, {d: float(CLOSE[d]) for d in DAYS}, [("2026-01-01", "1.0")], D1, 3.0,
                pull.values_at_flows(doc, records, ledger, at_flow, D1), D1)
            self.assertLessEqual(max(g for _, g in checks), pull.RECONCILIATION_TOLERANCE)
            return (pull.as_csv(equity, pull.EQUITY_COLUMNS), pull.as_csv(daily, pull.INCOME_COLUMNS),
                    pull.as_csv(transfers, pull.TRANSFER_COLUMNS))
        self.assertEqual(
            published(pull.add_computed_records(without(whole(), D2), [D2], candles(D2))),
            published(whole()))

    def test_a_fill_the_ledger_pages_lack_is_caught_by_the_record_after(self):
        doc = dict(without(whole(), D2), trade_responses=[json.dumps([t for t in FILLS if t["id"] != 2])])
        doc = pull.add_computed_records(doc, [D2], candles(D2))
        self.assertEqual(pull.check_entries(doc)[1], [D3])

    def test_an_entry_the_ledger_pages_lack_is_caught_by_the_record_after(self):
        doc = dict(without(whole(), D2), income_responses=[json.dumps([e for e in LEDGER if e["tranId"] != 4])])
        doc = pull.add_computed_records(doc, [D2], candles(D2))
        records, ledger = pull.daily_records(doc), pull.income_entries(doc)
        checks = pull.build(records, ledger, {}, [("2026-01-01", "1.0")], D1, 3.0)[3]
        # The wallet of D2 is the ledger's own, so the gap opens at the exchange's record of D3.
        self.assertEqual([d for d, gap in checks if gap > pull.RECONCILIATION_TOLERANCE], [D3])


class Waiting(unittest.TestCase):

    def test_a_day_waits_for_a_late_record_before_it_is_computed(self):
        self.assertEqual(pull.first_waiting([D2], at(D4, 14)), D2)
        self.assertEqual(pull.first_waiting([D2], at("2026-03-05", 14)), D2)
        self.assertIsNone(pull.first_waiting([D2], at("2026-03-06", 14)))

    def test_missing_days_in_a_row_wait_for_the_last(self):
        self.assertEqual(pull.first_waiting([D2, D3], at("2026-03-06", 14)), D2)
        self.assertIsNone(pull.first_waiting([D2, D3], at("2026-03-07", 14)))

    def test_an_earlier_gap_does_not_wait_for_a_later_one(self):
        self.assertEqual(pull.first_waiting([D1, D3], at("2026-03-06", 14)), D3)


class Telling(unittest.TestCase):

    def test_a_day_is_told_from_the_run_that_misses_it_to_the_one_that_computes_it(self):
        for later, told in (("2026-03-03", True), ("2026-03-06", True), ("2026-03-07", False)):
            notice = pull.missing_notice([(D2, "waiting")], at(later, 14))
            self.assertEqual(D2 in notice, told, later)

    def test_nothing_is_told_when_nothing_is_missing(self):
        self.assertEqual(pull.missing_notice([], at(D4)), "")


class Refusing(unittest.TestCase):

    def test_a_held_position_needs_the_public_price(self):
        with self.assertRaises(SystemExit):
            pull.add_computed_records(without(whole(), D2), [D2], {})

    def test_a_flat_day_needs_none(self):
        doc = dict(without(whole(), D2), trade_responses=["[]"])
        vos = json.loads(doc["daily_records_response"])["snapshotVos"]
        for v in vos:
            v["data"]["position"] = []
        doc["daily_records_response"] = json.dumps({"snapshotVos": vos})
        self.assertIn(D2, json.dumps([pull.ms_to_day(v["updateTime"]) for v in json.loads(
            pull.add_computed_records(doc, [D2], {})["daily_records_response"])["snapshotVos"]]))

    def test_a_fill_of_no_side_stops_the_run(self):
        doc = dict(without(whole(), D2), trade_responses=[json.dumps(
            FILLS + [fill(9, at(D2, 12), "BUY", "BOTH", "0.1", "50000.0")])])
        with self.assertRaises(SystemExit):
            pull.add_computed_records(doc, [D2], candles(D2))


class Publishing(unittest.TestCase):

    def setUp(self):
        self.root = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.root)
        self.path = os.path.join(self.root, "data/computed_days.csv")

    def publish(self, days, computed):
        return pull.publish(self.root, *series(days), PRIVATE, computed)

    def listed(self):
        with open(self.path) as f:
            return f.read().split()

    def test_a_record_that_computes_no_day_has_no_such_file(self):
        self.publish([(D1, 100), (D2, 110)], None)
        self.assertFalse(os.path.exists(self.path))

    def test_the_computed_days_are_listed_and_hashed(self):
        manifest = self.publish([(D1, 100), (D2, 110), (D3, 120)], [D2])
        self.assertEqual(self.listed(), ["date_utc", D2])
        with open(manifest) as f:
            self.assertIn("data/computed_days.csv", f.read())

    def test_a_day_stays_listed_when_its_record_comes_later(self):
        self.publish([(D1, 100), (D2, 110), (D3, 120)], [D2])
        self.publish([(D1, 100), (D2, 110), (D3, 120), (D4, 130)], [])
        self.assertEqual(self.listed(), ["date_utc", D2])

    def test_a_late_record_that_differs_from_the_published_figure_stops_the_run(self):
        self.publish([(D1, 100), (D2, 110), (D3, 120)], [D2])
        with self.assertRaises(SystemExit):
            self.publish([(D1, 100), (D2, 111), (D3, 120), (D4, 130)], [])


if __name__ == "__main__":
    unittest.main()
