<h1 align="center">Python exercises</h1>

<p align="center">30 command-line programs, including four revisions that handle unexpected input.</p>

<p align="center"><a href="README.md">Português</a> &nbsp;·&nbsp; <a href="exercicios">Exercises</a> &nbsp;·&nbsp; <a href="desafios">Challenges</a> &nbsp;·&nbsp; <a href="versoes_melhoradas">Revisions</a> &nbsp;·&nbsp; <a href="anotacoes">Notes</a> &nbsp;·&nbsp; <a href="VERIFICACAO.md">Test record</a></p>

<p align="center"><code>Python 3</code> &nbsp; <code>unittest</code> &nbsp; <code>Standard library</code></p>

## Try the name picker

The [first version](desafios/019_sorteio_de_nome.py) splits names at spaces. The [revision](versoes_melhoradas/03_sorteio_com_lista_validada.py) splits at commas, trims surrounding spaces and skips empty entries. This keeps “Ana Maria” together.

From the repository root, run the program with Python 3 and enter `, Ana Maria,` at the prompt.

```sh
python versoes_melhoradas/03_sorteio_com_lista_validada.py
```

```text
Digite os nomes separados por vírgulas: , Ana Maria,
O nome sorteado foi Ana Maria.
```

![Three fields become a single valid name, Ana Maria.](assets/nomes.svg)

On Windows, try `py` if `python` is unavailable. The exercises use the standard library.

## Run the regression tests

```sh
python -m unittest discover -s tests -v
```

The [three regression tests](tests/test_sorteio.py) cover empty input, compound names and mixed fields. Separately, **34 of 34 sample cases** passed across 30 programs on Python 3.12.16 after the [fix](https://github.com/ViniciusCavassani/estudos-python/pull/3).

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

Next I plan to practice reusable functions and handling missing values in sensor data.

---

<p align="center"><a href="https://github.com/ViniciusCavassani">Vinicius Cavassani</a> &nbsp;·&nbsp; <a href="https://github.com/ViniciusCavassani/Projects/blob/main/README.en.md">Sensor example</a> &nbsp;·&nbsp; <a href="https://github.com/ViniciusCavassani/estudos-python/issues/new">Open an issue</a></p>
