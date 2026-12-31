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

from holidays.financial.cboe import Cboe
from tests.common import CommonFinancialTests


class TestCboe(CommonFinancialTests, TestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass(Cboe)

    def test_2026(self):
        self.assertHolidaysInYear(
            2026,
            ("2026-01-01", "New Year's Day"),
            ("2026-01-19", "Martin Luther King Jr. Day"),
            ("2026-02-16", "Washington's Birthday"),
            ("2026-04-03", "Good Friday"),
            ("2026-05-25", "Memorial Day"),
            ("2026-06-19", "Juneteenth National Independence Day"),
            ("2026-07-03", "Independence Day (observed)"),
            ("2026-09-07", "Labor Day"),
            ("2026-11-26", "Thanksgiving Day"),
            ("2026-12-25", "Christmas Day"),
        )

    def test_2027(self):
        self.assertHolidaysInYear(
            2027,
            ("2027-01-01", "New Year's Day"),
            ("2027-01-18", "Martin Luther King Jr. Day"),
            ("2027-02-15", "Washington's Birthday"),
            ("2027-03-26", "Good Friday"),
            ("2027-05-31", "Memorial Day"),
            ("2027-06-18", "Juneteenth National Independence Day (observed)"),
            ("2027-07-05", "Independence Day (observed)"),
            ("2027-09-06", "Labor Day"),
            ("2027-11-25", "Thanksgiving Day"),
            ("2027-12-24", "Christmas Day (observed)"),
        )

    def test_half_day_2026(self):
        self.assertHalfDayHolidaysInYear(
            2026,
            ("2026-11-27", "Day after Thanksgiving Day (markets close at 1:00pm)"),
            ("2026-12-24", "Christmas Eve (markets close at 1:00pm)"),
        )

    def test_half_day_2027(self):
        self.assertHalfDayHolidaysInYear(
            2027,
            ("2027-11-26", "Day after Thanksgiving Day (markets close at 1:00pm)"),
        )

    def test_start_year(self):
        self.assertNoHolidays(Cboe(years=1972))
        self.assertHoliday(Cboe(years=1973), "1973-04-20")
