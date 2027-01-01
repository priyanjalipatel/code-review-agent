# blood-review

A code review agent written in [Blood](https://blood-lang.org).

**Status:** early. It lists what a branch changed and can ask a free local model to review one changed file.

## Set up

You need Linux, or macOS 15+ on Apple Silicon. On Linux, install Clang 16 or newer. On macOS, install the Xcode Command Line Tools.

1. Install [Blood](https://blood-lang.org) version 0.0.30. If you have a different version, Blood offers to download the right one.

   ```sh
   curl -fsSL https://blood-lang.org/install.sh | sh
   export PATH="$HOME/.blood/bin:$PATH"
   ```

2. Get the code and build it:

   ```sh
   git clone https://github.com/priyanjalipatel/code-review-agent.git
   cd code-review-agent
   blood build -o ./blood_review
   ```

3. Let your terminal find `blood_review` from any folder (repeat in each new terminal, or add it to your shell settings):

   ```sh
   export PATH="$PWD:$PATH"
   ```

## Use

Run it inside any Git project:

```sh
blood_review                 # compare the current branch with main
blood_review --base develop  # compare with another branch
blood_review --patch         # also print the changed lines
```

## Review a file

Needs [Ollama](https://ollama.com) running on this computer and a model:

```sh
ollama pull qwen2.5-coder:3b
blood_review --review src/app.py                  # review one changed file
blood_review --review src/app.py --model NAME     # use another Ollama model
```

Example output:

```
db.py:2: SQL injection vulnerability due to direct string concatenation of user input
```

Your code is sent only to the Ollama server on this computer; other addresses are refused. Changes over 16,000 bytes are refused too, because they might not fit in the model's memory. A small model misses bugs and raises false alarms, so "no problems found" is not proof that the code is correct.

## Notes

It compares commits only, so commit your work first. A renamed file shows as one deleted and one added.

## Test

```sh
blood test
tests/compare_with_git.sh ./blood_review
```

The second command checks the results against `git diff` in a throwaway repository.

## Measure

```sh
bench/run.py                 # needs Ollama; takes 1 to 3 minutes on a processor
bench/run.py --model NAME    # measure another Ollama model
```

This reviews 24 small files: 12 with a known bug and 12 correct versions of the same code. A bug counts as caught when a finding points at one of its lines, so read the explanations too. `bench/expected.tsv` lists the bugs.

| Model | Prompt | Bugs with a line match | Correct files with false alarms |
|---|---|---|---|
| `qwen2.5-coder:3b` (1 January 2027) | Original | 0 of 12 | 1 of 12 |
| `qwen2.5-coder:3b` (1 January 2027) | Verify the faulty statement (two runs) | 8 of 12 in both | 6 of 12, then 7 of 12 |

The revised prompt matched more bug lines but flagged at least half the correct files. In `13.py` it pointed to the right line yet reported a capitalization problem and missed the crash caused by a missing customer. These examples helped select the prompt, so results on other code may differ.


| File | Job |
|---|---|
| `main.blood` | Options and error messages |
| `changes.blood` | Reads the changes from Git |
| `review.blood` | Asks the model to review one file |
| `bench/` | Sample files and the script that measures the agent |
| `*_tests.blood` | Unit tests; the model's replies are faked |

## How to help

Work on your own branch and open a pull request. Run both test commands above first.

No Blood needed:

- Add sample files with known bugs, and correct versions of them, to `bench/`
- Try other free Ollama models with `bench/run.py` and add the results to the table
- Follow the setup steps on your computer and report what goes wrong

In Blood (`blood guide` explains the language):

- Improve the instructions sent to the model in `review.blood`, and measure the difference
- Double-check each finding to cut false alarms
- Review all changed files in one run
