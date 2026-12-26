"""Testes de terminal para o sorteio com lista validada."""

import subprocess
import sys
import unittest
from pathlib import Path

PROGRAMA = (Path(__file__).resolve().parents[1] / "versoes_melhoradas"
            / "03_sorteio_com_lista_validada.py")


class TestSorteio(unittest.TestCase):
    def executar(self, entrada):
        resultado = subprocess.run(
            [sys.executable, "-X", "utf8", str(PROGRAMA)],
            input=entrada + "\n", encoding="utf-8",
            capture_output=True, timeout=5, check=True,
        )
        return resultado.stdout.strip()

    def test_sem_nomes(self):
        for entrada in ("", " , , "):
            with self.subTest(entrada=entrada):
                self.assertTrue(self.executar(entrada).endswith("Nenhum nome foi informado."))

    def test_nome_composto(self):
        saida = self.executar(" , Ana Maria, ")
        self.assertTrue(saida.endswith("O nome sorteado foi Ana Maria."))

    def test_apenas_candidatos_validos(self):
        saida = self.executar("João, , Ana Maria, ")
        self.assertRegex(saida, r"O nome sorteado foi (João|Ana Maria)\.$")


if __name__ == "__main__":
    unittest.main()
