"""The Houseplant's Long Memory: writes the line to /output/entry.txt."""
import pathlib

TEXT = "Nothing to worry about: only the third leaf has gone, and the soil has been dry since the 4th."


def write_entry() -> None:
    target = pathlib.Path("/output")
    target.mkdir(exist_ok=True, parents=True)
    (target / "entry.txt").write_text(TEXT, encoding="utf-8")


write_entry()