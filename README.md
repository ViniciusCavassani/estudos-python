<h1 align="center">Estudos de Python</h1>

<p align="center">30 programas de terminal, incluindo quatro revisões que tratam entradas inesperadas.</p>

<p align="center"><a href="README.en.md">English</a> &nbsp;·&nbsp; <a href="exercicios">Exercícios</a> &nbsp;·&nbsp; <a href="desafios">Desafios</a> &nbsp;·&nbsp; <a href="versoes_melhoradas">Revisões</a> &nbsp;·&nbsp; <a href="anotacoes">Anotações</a> &nbsp;·&nbsp; <a href="VERIFICACAO.md">Verificação</a></p>

<p align="center"><code>Python 3</code> &nbsp; <code>unittest</code> &nbsp; <code>Biblioteca padrão</code></p>

## Experimente o sorteio

Como preservar o nome composto “Ana Maria” no sorteio? A [primeira versão](desafios/019_sorteio_de_nome.py) separa o texto por espaços. Na [revisão](versoes_melhoradas/03_sorteio_com_lista_validada.py), cada vírgula separa uma pessoa e os campos vazios são descartados.

Com Python 3, na raiz do repositório, rode o programa e digite `, Ana Maria,` quando ele solicitar os nomes.

```sh
python versoes_melhoradas/03_sorteio_com_lista_validada.py
```

```text
Digite os nomes separados por vírgulas: , Ana Maria,
O nome sorteado foi Ana Maria.
```

![As vírgulas produzem três campos. Depois da limpeza, resta apenas Ana Maria.](assets/nomes.svg)

No Windows, use `py` se o comando `python` não estiver disponível. Todos os programas usam a biblioteca padrão.

## Testar a correção

```sh
python -m unittest discover -s tests -v
```

Os [três testes do sorteio](tests/test_sorteio.py) conferem listas vazias, nomes compostos e campos misturados. A [verificação dos 30 programas](VERIFICACAO.md) foi feita separadamente com Python 3.12.16. Passaram **34 de 34 casos** após a [correção do erro de nome](https://github.com/ViniciusCavassani/estudos-python/pull/3).

## Compare as quatro revisões

| Pergunta | Primeira versão | Revisão |
| --- | --- | --- |
| O que ainda posso calcular se o divisor for zero? | [Operações](exercicios/operacoes/02_operacoes_aritmeticas.py) | [Verificação do divisor](versoes_melhoradas/01_operacoes_com_divisor_zero.py) |
| O que acontece com uma raiz de número negativo? | [Raiz quadrada](exercicios/operacoes/03_raiz_quadrada.py) | [Domínio real](versoes_melhoradas/02_raiz_com_validacao.py) |
| Como preservar nomes compostos? | [Sorteio](desafios/019_sorteio_de_nome.py) | [Entrada por vírgulas](versoes_melhoradas/03_sorteio_com_lista_validada.py) |
| Como conferir uma taxa informada pelo usuário? | [Taxa fixa](desafios/010_conversao_de_moeda.py) | [Taxa variável](versoes_melhoradas/04_conversao_com_taxa_informada.py) |

<details>
<summary>Ver mais três exemplos de terminal</summary>

Nos programas de terminal, digite os valores depois de cada pergunta.

### Saudação

```text
Digite seu nome: Ana
Prazer em te conhecer, Ana!
```

### Soma de inteiros

```text
Digite um valor: 7
Digite outro valor: 5
A soma entre 7 e 5 é igual a 12.
```

### Hipotenusa

```text
Digite o valor do cateto oposto: 3
Digite o valor do cateto adjacente: 4
A hipotenusa calculada é 5.00.
```

</details>

<details>
<summary>Catálogo completo dos exercícios e das anotações</summary>

### Primeiros passos

| Arquivo | Prática |
|---|---|
| [`01_ola_mundo.py`](exercicios/primeiros_passos/01_ola_mundo.py) | Saída de texto com `print` |
| [`02_saudacao.py`](exercicios/primeiros_passos/02_saudacao.py) | Entrada de texto e formatação |
| [`03_classificando_texto.py`](exercicios/primeiros_passos/03_classificando_texto.py) | Métodos básicos de strings |
| [`04_soma_de_inteiros.py`](exercicios/primeiros_passos/04_soma_de_inteiros.py) | Conversão para inteiro e soma |

### Exercícios de aula

| Arquivo | Prática |
|---|---|
| [`01_soma_basica.py`](exercicios/operacoes/01_soma_basica.py) | Leitura e soma de dois inteiros |
| [`02_operacoes_aritmeticas.py`](exercicios/operacoes/02_operacoes_aritmeticas.py) | Soma, produto, divisões e potência |
| [`03_raiz_quadrada.py`](exercicios/operacoes/03_raiz_quadrada.py) | Uso de `math.sqrt` |
| [`04_numero_aleatorio.py`](exercicios/operacoes/04_numero_aleatorio.py) | Uso de `random.randint` |

### Desafios

| Arquivo | Prática |
|---|---|
| [`003_soma.py`](desafios/003_soma.py) | Entrada de inteiros e soma |
| [`004_propriedades_de_texto.py`](desafios/004_propriedades_de_texto.py) | Classificação de strings |
| [`005_antecessor_sucessor.py`](desafios/005_antecessor_sucessor.py) | Operações com inteiros |
| [`006_dobro_triplo_raiz.py`](desafios/006_dobro_triplo_raiz.py) | Operações com números reais |
| [`007_media_de_notas.py`](desafios/007_media_de_notas.py) | Média aritmética |
| [`008_conversao_de_medidas.py`](desafios/008_conversao_de_medidas.py) | Conversão de metros |
| [`009_tabuada.py`](desafios/009_tabuada.py) | Multiplicação e saída formatada |
| [`010_conversao_de_moeda.py`](desafios/010_conversao_de_moeda.py) | Divisão com taxa fixa de exemplo |
| [`011_area_e_tinta.py`](desafios/011_area_e_tinta.py) | Área e proporção |
| [`012_desconto.py`](desafios/012_desconto.py) | Cálculo de porcentagem |
| [`013_aumento_salarial.py`](desafios/013_aumento_salarial.py) | Cálculo de porcentagem |
| [`014_celsius_fahrenheit.py`](desafios/014_celsius_fahrenheit.py) | Conversão de temperatura |
| [`015_aluguel_de_carro.py`](desafios/015_aluguel_de_carro.py) | Cálculo a partir de duas tarifas |
| [`016_parte_inteira.py`](desafios/016_parte_inteira.py) | Uso de `math.trunc` |
| [`017_hipotenusa.py`](desafios/017_hipotenusa.py) | Uso de `math.hypot` |
| [`018_trigonometria.py`](desafios/018_trigonometria.py) | Seno, cosseno e tangente |
| [`019_sorteio_de_nome.py`](desafios/019_sorteio_de_nome.py) | Escolha aleatória de um nome |
| [`020_ordem_de_apresentacao.py`](desafios/020_ordem_de_apresentacao.py) | Embaralhamento de uma lista |

### Versões melhoradas

As revisões exploram condições e validação de entradas. Compare cada arquivo com o exercício original e confira os [casos de teste](VERIFICACAO.md).

| Arquivo | O que foi ampliado |
|---|---|
| [`01_operacoes_com_divisor_zero.py`](versoes_melhoradas/01_operacoes_com_divisor_zero.py) | Evita calcular divisões quando o segundo valor é zero |
| [`02_raiz_com_validacao.py`](versoes_melhoradas/02_raiz_com_validacao.py) | Informa quando a entrada é negativa |
| [`03_sorteio_com_lista_validada.py`](versoes_melhoradas/03_sorteio_com_lista_validada.py) | Ignora nomes vazios e preserva nomes compostos |
| [`04_conversao_com_taxa_informada.py`](versoes_melhoradas/04_conversao_com_taxa_informada.py) | Solicita a taxa usada no cálculo em vez de fixá-la no código |

### Anotações

- [`tipos_e_entrada.md`](anotacoes/tipos_e_entrada.md): `input`, conversão de tipos e verificações de texto.
- [`operadores.md`](anotacoes/operadores.md): operadores e precedência.
- [`modulos.md`](anotacoes/modulos.md): exemplos com `math` e `random`.
- [`manipulacao_de_texto.md`](anotacoes/manipulacao_de_texto.md): métodos de strings usados nos exercícios.

</details>

## Próximos desafios

- [x] Repetir os dois casos do sorteio após a correção.
- [ ] Comparar entradas vazias, zero e texto em uma função de validação.
- [ ] Ler uma tabela CSV de sensores, calcular a média por sensor e documentar como tratar campos vazios.

## Observações

A taxa fixa de 5,50 é uma escolha didática. O sorteio original separa os nomes por espaços. A revisão separa os nomes por vírgulas e descarta espaços nas extremidades e entradas vazias. O áudio de um exercício com Pygame ficou fora do projeto porque os direitos de distribuição não foram confirmados.

---

<p align="center"><a href="https://github.com/ViniciusCavassani">Vinicius Cavassani</a> &nbsp;·&nbsp; <a href="https://github.com/ViniciusCavassani/Projects">Aplicação em sensores</a> &nbsp;·&nbsp; <a href="https://github.com/ViniciusCavassani/estudos-python/issues/new">Abrir issue</a></p>
