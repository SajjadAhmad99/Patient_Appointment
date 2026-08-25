from datetime import datetime,timedelta,date
import re
def normalize_date(value: str) -> str | None:

    if not value:
        return None

    value = value.strip().lower()

    today = date.today()

    if value == "today":
        return today.isoformat()

    if value in ["tomorrow", "tmrw"]:
        return (
            today + timedelta(days=1)
        ).isoformat()

    if value == "day after tomorrow":
        return (
            today + timedelta(days=2)
        ).isoformat()

    weekdays = {
        "monday": 0,
        "tuesday": 1,
        "wednesday": 2,
        "thursday": 3,
        "friday": 4,
        "saturday": 5,
        "sunday": 6
    }

    if value in weekdays:

        target_day = weekdays[value]

        days_ahead = (
            target_day - today.weekday()
        ) % 7

        if days_ahead == 0:
            days_ahead = 7

        return (
            today + timedelta(days=days_ahead)
        ).isoformat()

    match = re.fullmatch(
        r"next\s+"
        r"(monday|tuesday|wednesday|"
        r"thursday|friday|saturday|sunday)",
        value
    )

    if match:

        target_day = weekdays[match.group(1)]

        days_ahead = (
            target_day - today.weekday()
        ) % 7

        if days_ahead == 0:
            days_ahead = 7

        return (
            today + timedelta(days=days_ahead)
        ).isoformat()

    formats = [
        "%Y-%m-%d",
        "%d-%m-%Y",
        "%d/%m/%Y"
    ]

    for fmt in formats:

        try:

            parsed = datetime.strptime(
                value,
                fmt
            ).date()

            return parsed.isoformat()

        except ValueError:
            continue

    formats = [
        "%d %B",
        "%d %b",
        "%B %d",
        "%b %d"
    ]

    for fmt in formats:

        try:

            parsed = datetime.strptime(
                value,
                fmt
            )

            parsed = parsed.replace(
                year=today.year
            ).date()

            if parsed < today:

                parsed = parsed.replace(
                    year=today.year + 1
                )

            return parsed.isoformat()
        
        except ValueError:
                continue
        
    return None

def normalize_time(value: str) -> str | None:

    if not value:
        return None

    value = value.strip().lower()

    replacements = {
        " in the morning": " am",
        " in morning": " am",
        " in the afternoon": " pm",
        " in afternoon": " pm",
        " in the evening": " pm",
        " in evening": " pm",
        " in the night": " pm"
    }

    for old, new in replacements.items():

        value = value.replace(
            old,
            new
        )

    value = re.sub(
        r"\s+",
        " ",
        value
    ).strip()

    formats = [
        "%I %p",
        "%I:%M %p",
        "%I%p",
        "%I:%M%p",
    
    ]

    for fmt in formats:

        try:

            parsed = datetime.strptime(
                value,
                fmt
            )

            return parsed.strftime("%H:%M")

        except ValueError:
            continue

    formats_24 = [
        "%H:%M",
        "%H"
    ]

    for fmt in formats_24:

        try:

            parsed = datetime.strptime(
                value,
                fmt
            )

            return parsed.strftime("%H:%M")

        except ValueError:
            continue

    return None