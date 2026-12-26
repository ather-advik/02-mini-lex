# mini-lex

A compact lexer for a tiny arithmetic language. It turns source text into tokens while keeping each token’s starting character offset, which makes it easier to build and debug later compiler stages.

## How it works

The scanner recognizes decimal numbers, ASCII identifiers, parentheses, equals, and the arithmetic operators + - * / ^. Whitespace is skipped. Any other character stops scanning with a SyntaxError that reports its offset.

## Try it

From the repository root in PowerShell:

```powershell
$env:PYTHONPATH = "src"
from src.lexer import lex
print(lex("rate_2 = 3.5 + .25"))
```

The example is a reference calculation, not a measurement. The public function can also be imported directly from the package shown in `src/`.

## Check the code

```powershell
py -m unittest discover -s tests -v
```

The tests cover reference values and input checks. They are useful regression checks, not evidence that every physical condition or input range has been validated.

## Scope and limitations

This is lexical analysis only: there is no grammar, parser, evaluator, or error recovery. It is an educational example and should not be described as a complete programming language.

## Development note

AI assistance contributed to parts of the implementation, tests, and documentation. This is an experimental educational project; review the code and assumptions before relying on it. The repository license is in [LICENSE](LICENSE).
