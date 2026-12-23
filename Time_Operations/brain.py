"""Schedule and alarm parsing and persistence."""

from __future__ import annotations

import re
from pathlib import Path

_TIME_PATTERN = re.compile(r"(\d{1,2}:\d{2}\s*(?:AM|PM))", re.IGNORECASE)


def parse_input(input_text: str) -> tuple[str, str | None]:
    """Return a schedule record and normalized time."""
    match = _TIME_PATTERN.search(input_text)
    if not match:
        return "No valid time found in input", None

    formatted_time = match.group(1).replace(" ", "").upper()
    activity = input_text[:match.start()] + input_text[match.end():]
    for phrase in ("tell me", " at ", " to "):
        activity = re.sub(re.escape(phrase), " ", activity, flags=re.IGNORECASE)
    activity = " ".join(activity.split()).strip()
    return f"{formatted_time} = Sir tis is Your {activity} time", formatted_time


def save_to_file(output_text: str, time: str, filename: str | Path) -> None:
    """Upsert a schedule entry, creating its parent directory if needed."""
    path = Path(filename)
    path.parent.mkdir(parents=True, exist_ok=True)
    try:
        lines = path.read_text(encoding="utf-8").splitlines()
    except FileNotFoundError:
        lines = []

    replacement = []
    inserted = False
    for line in lines:
        if line.partition(" = ")[0].strip() == time:
            if not inserted:
                replacement.append(output_text)
                inserted = True
        else:
            replacement.append(line)
    if not inserted:
        replacement.append(output_text)
    path.write_text("\n".join(replacement) + "\n", encoding="utf-8")


def input_manage(input_text: str, filename: str | Path) -> bool:
    """Parse and persist a schedule using the caller-provided runtime path."""
    output, time = parse_input(input_text)
    if time is None:
        print(output)
        return False
    save_to_file(output, time, filename)
    print("Schedule_Data_Saved")
    return True


def parse_input_Alarm(input_text: str) -> str | None:
    """Extract and normalize the first alarm time."""
    match = _TIME_PATTERN.search(input_text)
    return match.group(1).replace(" ", "").upper() if match else None


def save_to_Alarmfile(time: str, filename: str | Path) -> None:
    """Persist an alarm using the caller-provided runtime path."""
    path = Path(filename)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(f"{time}\n", encoding="utf-8")


def input_manage_Alam(input_text: str, filename: str | Path) -> bool:
    """Parse and persist an alarm using the caller-provided runtime path."""
    alarm_time = parse_input_Alarm(input_text)
    if alarm_time is None:
        print("No valid time found in input")
        return False
    save_to_Alarmfile(alarm_time, filename)
    print("Alarm_Data_Saved")
    return True
