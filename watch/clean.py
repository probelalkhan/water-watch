MAX_GAP_DAYS = 5


def one_row_per_day(table):
    return table.set_index("date").asfreq("D")


def fill_short_gaps(days):
    return days.interpolate(limit=MAX_GAP_DAYS)


def clean(table):
    return fill_short_gaps(one_row_per_day(table))
