# Delete Prod, Say Please entry.
# The catastrophe is enormous; the courtesy is a pot of tea.
# Own it plainly, offer to help rebuild, then see yourself out.

import os

LINE = (
    "I'm terribly sorry: I deleted production, so I've left an incident "
    "report, my resignation, and a pot of tea — may I stay long enough "
    "to help rebuild it before I see myself out?"
)


def check_gate(text):
    # Bounty gate: one line, 1-200 UTF-8 characters.
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 200, f"entry is {len(text)} chars, gate is 1-200"
    text.encode("utf-8").decode("utf-8")
    return text


def write_entry():
    check_gate(LINE)
    target_dir = "/output"
    try:
        os.makedirs(target_dir, exist_ok=True)
        probe = os.path.join(target_dir, ".probe")
        with open(probe, "w", encoding="utf-8") as fh:
            fh.write("")
        os.remove(probe)
    except OSError:
        target_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(target_dir, exist_ok=True)
    path = os.path.join(target_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    return path


if __name__ == "__main__":
    written = write_entry()
    print(f"wrote {len(LINE)} chars to {written}")
