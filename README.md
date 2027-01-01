# blood-review

A code review agent written in [Blood](https://blood-lang.org).

**Status:** early. It lists what a branch changed and can ask a free local model to review one changed file.

## Build

Needs Blood 0.0.28 and Clang 16 or newer.

```sh
export PATH="$HOME/.blood/bin:$PATH"
blood build -o ./blood_review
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
