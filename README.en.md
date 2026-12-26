# Python exercises

[Português](README.md) · [Test record](VERIFICACAO.md)

This repository tracks my first Python programs. It contains eight introductory exercises, eighteen numbered challenges and four revisions that explore input validation. The programs use the Python standard library.

## Try a pair

Run each program separately from the repository root. Use Python 3 and enter one value per prompt.

1. Run `python exercicios/operacoes/02_operacoes_aritmeticas.py` with 6 and 2.
2. Run `python versoes_melhoradas/01_operacoes_com_divisor_zero.py` with 7 and 0.
3. Check which operations can still run when division is unavailable.

On Windows, the Python launcher may be available as `py`.

## Explore the exercises

- [Types and input](exercicios/primeiros_passos) · [Basic operations](exercicios/operacoes)
- [Numbered challenges](desafios) · [Study notes in Portuguese](anotacoes)
- [Revised versions](versoes_melhoradas) covering division, square roots, name selection and user-supplied conversion rates.

## Verification

All 34 sample cases passed with Python 3.12.16 after the [name picker](versoes_melhoradas/03_sorteio_com_lista_validada.py) fix. [Issue #1](https://github.com/ViniciusCavassani/estudos-python/issues/1) records the original failure. Run the regression tests from the repository root with `python -m unittest discover -s tests -v`. They cover empty lists, compound names and mixed entries.

Next I plan to practice reusable functions and handling missing values in sensor data.
