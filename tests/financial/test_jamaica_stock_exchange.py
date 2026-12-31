#  holidays
#  --------
#  A fast, efficient Python library for generating country, province and state
#  specific sets of holidays on the fly. It aims to make determining whether a
#  specific date is a holiday as fast and flexible as possible.
#
#  Authors: Vacanza Team and individual contributors (see CONTRIBUTORS file)
#           dr-prodigy <dr.prodigy.github@gmail.com> (c) 2017-2023
#           ryanss <ryanssdev@icloud.com> (c) 2014-2017
#  Website: https://github.com/vacanza/holidays
#  License: MIT (see LICENSE file)

from unittest import TestCase

from holidays.financial.jamaica_stock_exchange import JamaicaStockExchange
from tests.common import CommonFinancialTests


class TestJamaicaStockExchange(CommonFinancialTests, TestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass(JamaicaStockExchange)

    def test_code(self):
        self.assertIsNone(getattr(self.holidays, "country", None))

    def test_2025(self):
        # No holiday falls on a Sunday, so the exchange's table shows no substitute days.
        self.assertHolidaysInYear(
            2025,
            ("2025-01-01", "New Year's Day"),
            ("2025-03-05", "Ash Wednesday"),
            ("2025-04-18", "Good Friday"),
            ("2025-04-21", "Easter Monday"),
            ("2025-05-23", "National Labour Day"),
            ("2025-08-01", "Emancipation Day"),
            ("2025-08-06", "Independence Day"),
            ("2025-10-20", "National Heroes Day"),
            ("2025-12-25", "Christmas Day"),
            ("2025-12-26", "Boxing Day"),
        )

    def test_2026(self):
        # Labour Day falls on Saturday 23 May and is observed on Monday 25 May.
        # Emancipation Day and Boxing Day also fall on Saturdays, with no substitute.
        self.assertHolidaysInYear(
            2026,
            ("2026-01-01", "New Year's Day"),
            ("2026-02-18", "Ash Wednesday"),
            ("2026-04-03", "Good Friday"),
            ("2026-04-06", "Easter Monday"),
            ("2026-05-23", "National Labour Day"),
            ("2026-05-25", "National Labour Day (observed)"),
            ("2026-08-01", "Emancipation Day"),
            ("2026-08-06", "Independence Day"),
            ("2026-10-19", "National Heroes Day"),
            ("2026-12-25", "Christmas Day"),
            ("2026-12-26", "Boxing Day"),
        )

    def test_2027(self):
        # Three Sunday holidays: Labour Day 23 May, Emancipation Day 1 August and
        # Boxing Day 26 December, each observed on the following Monday.
        self.assertHolidaysInYear(
            2027,
            ("2027-01-01", "New Year's Day"),
            ("2027-02-10", "Ash Wednesday"),
            ("2027-03-26", "Good Friday"),
            ("2027-03-29", "Easter Monday"),
            ("2027-05-23", "National Labour Day"),
            ("2027-05-24", "National Labour Day (observed)"),
            ("2027-08-01", "Emancipation Day"),
            ("2027-08-02", "Emancipation Day (observed)"),
            ("2027-08-06", "Independence Day"),
            ("2027-10-18", "National Heroes Day"),
            ("2027-12-25", "Christmas Day"),
            ("2027-12-26", "Boxing Day"),
            ("2027-12-27", "Boxing Day (observed)"),
        )

    def test_sunday_substitutes(self):
        # Every Sunday holiday in the three published years, and the Monday the
        # exchange moves it to. Saturday holidays get no substitute.
        for sunday, monday in (
            ("2026-05-23", "2026-05-25"),
            ("2027-05-23", "2027-05-24"),
            ("2027-08-01", "2027-08-02"),
            ("2027-12-26", "2027-12-27"),
        ):
            self.assertHoliday(sunday, monday)
            self.assertIn("(observed)", self.holidays[monday])

    def test_start_year(self):
        self.assertNoHolidays(JamaicaStockExchange(years=1968))
