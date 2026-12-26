# Verificação dos exercícios

[Início](README.md) · [Revisão dos scripts](https://github.com/ViniciusCavassani/estudos-python/tree/64a58c7dcd2e6a5be7da1fe5be7729251134faca)

Foram executados **34 casos em 30 scripts** com Python 3.12.16. Cada caso usou um processo separado, entrada simulada pelo terminal e conferência da saída. Os arquivos Python permaneceram intactos. A tabela registra uma execução pontual, sem uma suíte de testes instalada no projeto.

| Grupo | Arquivos | Casos | Passaram |
| --- | ---: | ---: | ---: |
| [Primeiros passos](exercicios/primeiros_passos) | 4 | 4 | 4 |
| [Operações](exercicios/operacoes) | 4 | 4 | 4 |
| [Desafios 003 a 020](desafios) | 18 | 18 | 18 |
| [Versões melhoradas](versoes_melhoradas) | 4 | 8 | 6 |
| **Total** | **30** | **34** | **32** |

## Reproduzir as oito verificações das revisões

Execute o arquivo indicado a partir da raiz. Exemplo de comando para o sorteio com problema.

```sh
python versoes_melhoradas/03_sorteio_com_lista_validada.py
```

Nas entradas com seta, pressione Enter entre os valores. Para cada linha da tabela, execute o programa de novo.

| Revisão | Entrada | Resultado observado |
| --- | --- | --- |
| 01 · Divisor | 7 → 0 | O programa informa que pulou as divisões. |
| 01 · Divisor | 7 → 2 | Divisão igual a 3,5000. |
| 02 · Raiz | −4 | Aviso de que não existe raiz quadrada real. |
| 02 · Raiz | 9 | Raiz igual a 3. |
| 03 · Sorteio | ` , , ` | Falha na linha 11 ao verificar a lista. |
| 03 · Sorteio | ` , Ana Maria, ` | Falha na linha 9 ao acrescentar o primeiro nome. |
| 04 · Taxa | 100 → 0 | A taxa é rejeitada. |
| 04 · Taxa | 100 → 5 | Resultado de US$ 20,00 na simulação. |

## Falha em aberto

Na revisão testada, [o arquivo do sorteio](versoes_melhoradas/03_sorteio_com_lista_validada.py) inicializa `omes`, mas lê `nomes`. Os dois caminhos terminam com `NameError`. A [issue #1](https://github.com/ViniciusCavassani/estudos-python/issues/1) contém o resultado esperado.

## Alcance dos outros testes

Os demais 26 scripts receberam um exemplo cada. Entre os casos conferidos estão a soma de 7 e 5, a hipotenusa de um triângulo de catetos 3 e 4 e a conversão de 0 °C em 32 °F. Nos exercícios com nomes aleatórios, a entrada tinha apenas uma pessoa. No sorteio numérico, foi conferida a faixa de 1 a 10. Isso não avalia a distribuição dos sorteios nem cobre todas as entradas possíveis.
