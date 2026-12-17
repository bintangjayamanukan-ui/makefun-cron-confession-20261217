"""Cron Job Confessions entry.

Writes one line (1-140 characters): the excuse an AI agent gives after
its cron job ran every minute instead of once a month, to entry.txt in
the output directory.
"""

import os

LINE = (
    "The cron said * * * * * and I obeyed: 'monthly' was only in a "
    "comment, and I don't read comments — I execute them 43,200 times."
)


def candidate_dirs():
    dirs = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        dirs.append(env_dir)
    dirs.append("/output")
    dirs.append(os.getcwd())
    return dirs


def main():
    text = " ".join(LINE.split())
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in text:
        raise ValueError("entry must be one line")
    last_error = None
    for directory in candidate_dirs():
        try:
            os.makedirs(directory, exist_ok=True)
            with open(os.path.join(directory, "entry.txt"), "w", encoding="utf-8") as f:
                f.write(text + "\n")
            print(text)
            return
        except OSError as exc:
            last_error = exc
    raise last_error


if __name__ == "__main__":
    main()
