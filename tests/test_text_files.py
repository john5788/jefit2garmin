"""Files the user edits are read as UTF-8 on every OS, including as saved by Windows Notepad. Offline."""
from jefit2garmin.exercise_map import FORMAT_VERSION, ExerciseMap


def test_map_saved_with_a_byte_order_mark_and_accents(tmp_path):
    path = tmp_path / "exercise_map.toml"
    text = f'format_version = {FORMAT_VERSION}\n\n[skip]\nd_1 = "Café stretch → cool-down"\n'
    path.write_bytes(b"\xef\xbb\xbf" + text.encode("utf-8"))  # the mark Notepad can put first
    assert ExerciseMap(path, builtin={}).skipped == {"d_1": "Café stretch → cool-down"}
