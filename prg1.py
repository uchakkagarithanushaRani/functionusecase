def return_month_days(month):
    if month in['apirl', 'june', 'september','november']:
        return 30
    elif month in ['jan', 'march','may', 'july', 'august', 'october','december']:
        return 31
    else:
        return 28
print(return_month_days('June'.lower()))
