# mini-lex
A small lexer for numeric literals, identifiers, whitespace and arithmetic operators. Tokens include kind, source text and starting offset. Unknown characters raise a location-bearing `SyntaxError`.

Run `python -m unittest discover -s tests -v`. This repository contains lexical analysis only, not a parser, evaluator or production language implementation. Experimental compiler exercise; AI assistance was used.

From the repository root in PowerShell, run:

```powershell
$env:PYTHONPATH = "src"
py -m unittest discover -s tests -v
```

Import the project-specific `solve` function from the package named in its source folder. The test file contains the verified reference input and expected result.
