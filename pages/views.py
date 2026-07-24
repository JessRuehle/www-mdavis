import calendar as calendar_module
from datetime import date

from django.shortcuts import render

from .events import RECURRING_EVENTS


def home(request):
    context = {'years_since_1970': date.today().year - 1970}
    return render(request, 'pages/home.html', context)


def calendar(request, year=None, month=None):
    today = date.today()
    year = year or today.year
    month = month or today.month

    prev_year, prev_month = (year - 1, 12) if month == 1 else (year, month - 1)
    next_year, next_month = (year + 1, 1) if month == 12 else (year, month + 1)

    cal = calendar_module.Calendar(firstweekday=6)

    events_by_day = {}
    for event_month, event_day, title in RECURRING_EVENTS:
        if event_month == month:
            events_by_day.setdefault(event_day, []).append(title)

    month_events = sorted(
        (event_day, title)
        for event_month, event_day, title in RECURRING_EVENTS
        if event_month == month
    )

    context = {
        'month_name': date(year, month, 1).strftime('%B %Y'),
        'month_label': date(year, month, 1).strftime('%B'),
        'weekday_labels': ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'],
        'weeks': cal.monthdayscalendar(year, month),
        'today_day': today.day if (year, month) == (today.year, today.month) else None,
        'events_by_day': events_by_day,
        'month_events': month_events,
        'prev_year': prev_year,
        'prev_month': prev_month,
        'next_year': next_year,
        'next_month': next_month,
    }
    return render(request, 'pages/calendar.html', context)


def gallery(request):
    return render(request, 'pages/gallery.html')
