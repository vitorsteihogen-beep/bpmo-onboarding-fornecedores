"""
Testes unitários — Validador de Codificação de Documentos BPMO
Grupo [Empresa] | Padrão: EMPRESA-TIPO-ÁREA-NNN
"""

import json
import sys
import tempfile
import unittest
from pathlib import Path

# Garante que src/ está no path ao rodar a partir de qualquer diretório
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from validador_documentos import validate_document_code, register_document


class TestValidateDocumentCode(unittest.TestCase):

    # ------------------------------------------------------------------
    # Casos válidos
    # ------------------------------------------------------------------

    def test_codigo_valido_holding(self):
        result = validate_document_code("HLD-PRO-RH-001")
        self.assertTrue(result["valid"])
        self.assertEqual(result["empresa"], "HLD")
        self.assertEqual(result["tipo"], "PRO")
        self.assertEqual(result["area"], "RH")
        self.assertEqual(result["numero"], "001")
        self.assertEqual(result["errors"], [])

    def test_codigo_valido_g7(self):
        result = validate_document_code("G7-PRC-COM-042")
        self.assertTrue(result["valid"])
        self.assertEqual(result["empresa"], "G7")

    def test_codigo_valido_eun(self):
        result = validate_document_code("EUN-POL-FIN-099")
        self.assertTrue(result["valid"])
        self.assertEqual(result["area"], "FIN")

    def test_todas_areas_validas(self):
        areas = ["RH", "FIN", "TEC", "COM", "PSV", "BPM"]
        for area in areas:
            with self.subTest(area=area):
                result = validate_document_code(f"HLD-PRO-{area}-001")
                self.assertTrue(result["valid"], f"Área {area} deveria ser válida")

    def test_todos_tipos_validos(self):
        for tipo in ["PRO", "PRC", "POL"]:
            with self.subTest(tipo=tipo):
                result = validate_document_code(f"HLD-{tipo}-RH-001")
                self.assertTrue(result["valid"])

    def test_input_lowercase_normalizado(self):
        result = validate_document_code("hld-pro-rh-001")
        self.assertTrue(result["valid"])

    def test_input_com_espaco_normalizado(self):
        result = validate_document_code("  HLD-PRO-RH-001  ")
        self.assertTrue(result["valid"])

    # ------------------------------------------------------------------
    # Empresa inválida
    # ------------------------------------------------------------------

    def test_empresa_invalida(self):
        result = validate_document_code("XYZ-PRO-RH-001")
        self.assertFalse(result["valid"])
        self.assertTrue(any("XYZ" in e for e in result["errors"]))

    # ------------------------------------------------------------------
    # Tipo inválido
    # ------------------------------------------------------------------

    def test_tipo_invalido(self):
        result = validate_document_code("HLD-DOC-RH-001")
        self.assertFalse(result["valid"])
        self.assertTrue(any("DOC" in e for e in result["errors"]))

    # ------------------------------------------------------------------
    # Área inválida
    # ------------------------------------------------------------------

    def test_area_invalida(self):
        result = validate_document_code("HLD-PRO-MKT-001")
        self.assertFalse(result["valid"])
        self.assertTrue(any("MKT" in e for e in result["errors"]))

    # ------------------------------------------------------------------
    # Formato inválido
    # ------------------------------------------------------------------

    def test_separador_underscore(self):
        result = validate_document_code("HLD_PRO_RH_001")
        self.assertFalse(result["valid"])
        self.assertIn("Formato inválido", result["errors"][0])

    def test_numero_com_letras(self):
        result = validate_document_code("HLD-PRO-RH-A01")
        self.assertFalse(result["valid"])

    def test_numero_com_dois_digitos(self):
        result = validate_document_code("HLD-PRO-RH-01")
        self.assertFalse(result["valid"])

    def test_campos_faltando(self):
        result = validate_document_code("HLD-PRO-001")
        self.assertFalse(result["valid"])

    def test_string_vazia(self):
        result = validate_document_code("")
        self.assertFalse(result["valid"])

    def test_multiplos_erros_acumulados(self):
        result = validate_document_code("XYZ-DOC-MKT-001")
        self.assertFalse(result["valid"])
        self.assertEqual(len(result["errors"]), 3)

    # ------------------------------------------------------------------
    # Campos descritivos no resultado válido
    # ------------------------------------------------------------------

    def test_descricoes_preenchidas_quando_valido(self):
        result = validate_document_code("HLD-PRO-RH-001")
        self.assertIn("empresa_descricao", result)
        self.assertIn("tipo_descricao", result)
        self.assertIn("area_descricao", result)
        self.assertEqual(result["empresa_descricao"], "Holding [Empresa]")
        self.assertEqual(result["tipo_descricao"], "Processo")
        self.assertEqual(result["area_descricao"], "Recursos Humanos")


class TestRegisterDocument(unittest.TestCase):

    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.log_path = Path(self._tmp.name) / "auditoria.json"

    def tearDown(self):
        self._tmp.cleanup()

    def test_registro_aprovado_grava_log(self):
        entry = register_document(
            "HLD-PRO-RH-001",
            "Processo de Onboarding",
            "Vitor Steihogen",
            log_path=self.log_path,
        )
        self.assertEqual(entry["status"], "APROVADO")
        self.assertTrue(self.log_path.exists())

    def test_registro_rejeitado_grava_log(self):
        entry = register_document(
            "XYZ-DOC-MKT-001",
            "Documento inválido",
            "Analista Teste",
            log_path=self.log_path,
        )
        self.assertEqual(entry["status"], "REJEITADO")

    def test_log_acumula_multiplos_registros(self):
        for i in range(3):
            register_document(
                "HLD-PRO-RH-001",
                f"Documento {i}",
                "Vitor Steihogen",
                log_path=self.log_path,
            )
        with self.log_path.open(encoding="utf-8") as f:
            log = json.load(f)
        self.assertEqual(log["resumo"]["total"], 3)
        self.assertEqual(len(log["registros"]), 3)

    def test_resumo_contadores_corretos(self):
        register_document("HLD-PRO-RH-001", "Válido", "VS", log_path=self.log_path)
        register_document("XYZ-PRO-RH-001", "Inválido", "VS", log_path=self.log_path)
        with self.log_path.open(encoding="utf-8") as f:
            log = json.load(f)
        self.assertEqual(log["resumo"]["aprovados"], 1)
        self.assertEqual(log["resumo"]["rejeitados"], 1)

    def test_entrada_contem_campos_obrigatorios(self):
        entry = register_document(
            "HLD-PRO-RH-001",
            "Processo de Onboarding",
            "Vitor Steihogen",
            log_path=self.log_path,
        )
        for campo in ("id", "codigo", "titulo", "responsavel", "timestamp", "status", "validacao"):
            with self.subTest(campo=campo):
                self.assertIn(campo, entry)

    def test_log_e_json_valido(self):
        register_document("HLD-PRO-RH-001", "Teste", "VS", log_path=self.log_path)
        with self.log_path.open(encoding="utf-8") as f:
            data = json.load(f)
        self.assertIsInstance(data, dict)


if __name__ == "__main__":
    unittest.main(verbosity=2)
