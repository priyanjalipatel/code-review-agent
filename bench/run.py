#!/usr/bin/env python3
"""Measures how many known bugs blood_review catches, and how often it raises a false alarm.

Usage: bench/run.py [--bin ./blood_review] [--model NAME]

A bug counts as caught when a finding points at one of its lines. That does not prove the
explanation is right, so read the findings as well as the totals.
"""
import argparse, csv, re, shutil, subprocess, sys, tempfile, time
from pathlib import Path

HERE = Path(__file__).resolve().parent


def git(repo, *args):
    settings = ["-c", "user.name=bench", "-c", "user.email=bench@example.com", "-c", "commit.gpgsign=false"]
    subprocess.run(["git", *settings, *args], cwd=repo, check=True, stdout=subprocess.DEVNULL)


def make_repo(repo):
    """Commits the old files on main and the new ones on a branch."""
    git(repo, "init", "-q", "-b", "main")
    for side, branch in (("before", None), ("after", "change")):
        if branch:
            git(repo, "switch", "-qc", branch)
        for file in (HERE / side).iterdir():
            shutil.copy(file, repo / file.name)
        git(repo, "add", ".")
        git(repo, "commit", "-qm", side)


def main():
    options = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    options.add_argument("--bin", default="./blood_review", help="the built program")
    options.add_argument("--model", default="qwen2.5-coder:3b", help="the Ollama model to measure")
    args = options.parse_args()
    program = str(Path(args.bin).resolve())
    with open(HERE / "expected.tsv", newline="") as f:
        cases = list(csv.DictReader(f, delimiter="\t"))

    caught = bugs = alarms = correct = elsewhere = errors = 0
    start = time.monotonic()
    with tempfile.TemporaryDirectory() as folder:
        make_repo(Path(folder))
        for case in cases:
            name = case["file"]
            bug_lines = set() if case["bug_lines"] == "-" else {int(n) for n in case["bug_lines"].split(",")}
            run = subprocess.run([program, "--review", name, "--model", args.model],
                                 cwd=folder, capture_output=True, text=True)
            if run.returncode != 0:
                errors += 1
                print(f"ERROR        {name}  {run.stderr.strip().splitlines()[-1]}", flush=True)
                continue
            lines = [int(n) for n in re.findall(rf"^{re.escape(name)}:(\d+): ", run.stdout, re.M)]
            if bug_lines:
                bugs += 1
                hit = any(n in bug_lines for n in lines)
                caught += hit
                elsewhere += sum(n not in bug_lines for n in lines)
                verdict = "caught" if hit else "MISSED"
            else:
                correct += 1
                alarms += bool(lines)
                verdict = "FALSE ALARM" if lines else "quiet"
            print(f"{verdict:<12} {name}  {case['note']}", flush=True)
            for line in run.stdout.splitlines() if lines else []:
                print(f"             {line}", flush=True)

    print(f"\n{args.model}, {time.monotonic() - start:.0f} s")
    print(f"Bugs caught:                {caught} of {bugs}")
    print(f"Correct files with alarms:  {alarms} of {correct}")
    print(f"Findings on other lines of buggy files: {elsewhere}")
    if errors:
        print(f"Files not reviewed:         {errors}")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
