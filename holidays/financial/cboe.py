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

from holidays.financial.ny_stock_exchange import NewYorkStockExchange


class Cboe(NewYorkStockExchange):
    """Cboe Global Markets holidays.

    References:
        * [Hours & Holidays](https://web.archive.org/web/20261231145000/https://www.cboe.com/about/hours/us-options/)
    """

    market = "XCBO"
    parent_entity = NewYorkStockExchange
    # Cboe Options Exchange began trading on April 26, 1973.
    start_year = 1973


class XCBO(Cboe):
    pass


class CBOE(Cboe):
    pass
