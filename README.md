# blood-review

A code review agent written in [Blood](https://blood-lang.org).

**Status:** early. It lists what a branch changed and can ask a free local model to review one changed file.

## Set up

You need Linux, or macOS 15+ on Apple Silicon. On Linux, install Clang 16 or newer. On macOS, install the Xcode Command Line Tools.

1. Install [Blood](https://blood-lang.org). This project uses version 0.0.28; if yours differs, Blood offers to download the right one.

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

## Files

| File | Job |
|---|---|
| `main.blood` | Options and error messages |
| `changes.blood` | Reads the changes from Git |
| `review.blood` | Asks the model to review one file |
| `*_tests.blood` | Unit tests; the model's replies are faked |

## How to help

Work on your own branch and open a pull request. Run both test commands above first.

No Blood needed:

- Collect small code samples with known bugs, and some correct ones
- Try other free Ollama models and compare what they catch
- Follow the setup steps on your computer and report what goes wrong

In Blood (`blood guide` explains the language):

- Measure how many bugs the agent catches and how often it raises a false alarm
- Double-check each finding to cut false alarms
- Review all changed files in one run
