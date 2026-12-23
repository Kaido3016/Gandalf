from pathlib import Path

from Time_Operations.brain import input_manage, input_manage_Alam


def test_schedule_is_written_to_injected_runtime_path(tmp_path):
    destination = tmp_path / ".runtime" / "schedule.txt"
    assert input_manage("tell me to drink water at 7:30 PM", destination)
    assert destination.read_text(encoding="utf-8").startswith("07:30PM =")
    assert destination.exists()


def test_alarm_is_written_to_injected_runtime_path(tmp_path):
    destination = tmp_path / ".runtime" / "alarm_data.txt"
    assert input_manage_Alam("set alarm at 8:15 AM", destination)
    assert destination.read_text(encoding="utf-8") == "08:15AM\n"


def test_invalid_time_does_not_create_schedule_file(tmp_path):
    destination = tmp_path / "schedule.txt"
    assert not input_manage("tell me to drink water", destination)
    assert not destination.exists()
