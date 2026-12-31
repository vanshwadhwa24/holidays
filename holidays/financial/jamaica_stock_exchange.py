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

from holidays.countries.jamaica import Jamaica
from holidays.helpers import tr
from holidays.observed_holiday_base import SUN_TO_NEXT_MON


class JamaicaStockExchange(Jamaica):
    """Jamaica Stock Exchange (JSE) holidays.

    References:
        * [Public Holidays](https://www.jamstockex.com/investors/public-holidays/)
    """

    country = None  # type: ignore[assignment]
    market = "XJAM"
    parent_entity = Jamaica
    # The exchange has traded since 1969.
    start_year = 1969

    def _populate_public_holidays(self):
        super()._populate_public_holidays()

        # The exchange observes Boxing Day on the following Monday when December 26
        # falls on a Sunday. The country calendar carries this only as a static patch
        # for 2010 and 2021; the exchange's own table shows it for 2027 as well.
        self._add_observed(self._add_holiday_dec_26(tr("Boxing Day")), rule=SUN_TO_NEXT_MON)


class XJAM(JamaicaStockExchange):
    pass
