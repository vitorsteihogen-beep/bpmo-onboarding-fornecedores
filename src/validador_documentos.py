"""
BPMO — Validador de Codificação de Documentos
Grupo [Empresa] | Padrão: EMPRESA-TIPO-ÁREA-NNN

Valida o código único de documentos contra o padrão [Empresa] e gera
log de auditoria em JSON a cada registro realizado.
"""

import re
import json
import os
import sys
from datetime import datetime
from pathlib import Path
from typing import Optional

# ---------------------------------------------------------------------------
# Domínios válidos conforme Metodologia BPMO — Grupo [Empresa]
# ---------------------------------------------------------------------------
VALID_EMPRESAS: dict[str, str] = {
    "HLD": "Holding [Empresa]",
    "G7":  "G7 Assessoria",
    "EUN": "Eu na Europa",
}

VALID_TIPOS: dict[str, str] = {
    "PRO": "Processo",
    "PRC": "Procedimento",
    "POL": "Política",
}

VALID_AREAS: dict[str, str] = {
    "RH":  "Recursos Humanos",
    "FIN": "Financeiro",
    "TEC": "Tecnologia",
    "COM": "Comercial",
    "PSV": "Pós-Vendas",
    "BPM": "BPMO",
}

_PATTERN = re.compile(r"^([A-Z]{2,4})-([A-Z]{2,4})-([A-Z]{2,4})-(\d{3})$")

DEFAULT_LOG_PATH = Path("logs") / "auditoria.json"


# ---------------------------------------------------------------------------
# Validação
# ---------------------------------------------------------------------------

def validate_document_code(code: str) -> dict:
    """
    Valida um código de documento contra o padrão EMPRESA-TIPO-ÁREA-NNN.

    Retorna um dicionário com:
      - valid (bool)
      - errors (list[str])
      - campos extraídos quando válido
    """
    result: dict = {
        "code": code.strip().upper(),
        "valid": False,
        "errors": [],
        "timestamp": datetime.now().isoformat(),
    }

    match = _PATTERN.match(result["code"])
    if not match:
        result["errors"].append(
            "Formato inválido. Esperado: EMPRESA-TIPO-ÁREA-NNN  (ex: HLD-PRO-RH-001)"
        )
        return result

    empresa, tipo, area, numero = match.groups()

    if empresa not in VALID_EMPRESAS:
        result["errors"].append(
            f"Empresa '{empresa}' não reconhecida. "
            f"Valores aceitos: {', '.join(sorted(VALID_EMPRESAS))}"
        )

    if tipo not in VALID_TIPOS:
        result["errors"].append(
            f"Tipo '{tipo}' não reconhecido. "
            f"Valores aceitos: {', '.join(sorted(VALID_TIPOS))}"
        )

    if area not in VALID_AREAS:
        result["errors"].append(
            f"Área '{area}' não reconhecida. "
            f"Valores aceitos: {', '.join(sorted(VALID_AREAS))}"
        )

    if not result["errors"]:
        result.update(
            {
                "valid": True,
                "empresa": empresa,
                "empresa_descricao": VALID_EMPRESAS[empresa],
                "tipo": tipo,
                "tipo_descricao": VALID_TIPOS[tipo],
                "area": area,
                "area_descricao": VALID_AREAS[area],
                "numero": numero,
            }
        )

    return result


# ---------------------------------------------------------------------------
# Registro com log de auditoria
# ---------------------------------------------------------------------------

def _load_log(log_path: Path) -> dict:
    if log_path.exists():
        with log_path.open("r", encoding="utf-8") as f:
            return json.load(f)
    return {
        "projeto": "BPMO — Onboarding de Fornecedores | Grupo [Empresa]",
        "registros": [],
        "resumo": {"total": 0, "aprovados": 0, "rejeitados": 0},
        "criado_em": datetime.now().isoformat(),
    }


def _save_log(log_data: dict, log_path: Path) -> None:
    log_path.parent.mkdir(parents=True, exist_ok=True)
    with log_path.open("w", encoding="utf-8") as f:
        json.dump(log_data, f, ensure_ascii=False, indent=2)


def register_document(
    code: str,
    titulo: str,
    responsavel: str,
    log_path: Optional[Path] = None,
) -> dict:
    """
    Valida e registra um documento, gravando a entrada no log de auditoria JSON.

    Args:
        code:         Código do documento (ex: HLD-PRO-RH-001)
        titulo:       Título descritivo do documento
        responsavel:  Nome do responsável pelo registro
        log_path:     Caminho do arquivo de log (padrão: logs/auditoria.json)

    Returns:
        Dicionário com o resultado do registro.
    """
    if log_path is None:
        log_path = DEFAULT_LOG_PATH

    validation = validate_document_code(code)

    entry = {
        "id": f"REG-{datetime.now().strftime('%Y%m%d%H%M%S%f')[:19]}",
        "codigo": validation["code"],
        "titulo": titulo,
        "responsavel": responsavel,
        "timestamp": datetime.now().isoformat(),
        "status": "APROVADO" if validation["valid"] else "REJEITADO",
        "validacao": validation,
    }

    log_data = _load_log(log_path)
    log_data["registros"].append(entry)
    log_data["resumo"]["total"] += 1
    log_data["resumo"]["aprovados" if entry["status"] == "APROVADO" else "rejeitados"] += 1
    log_data["ultima_atualizacao"] = datetime.now().isoformat()
    _save_log(log_data, log_path)

    return entry


# ---------------------------------------------------------------------------
# CLI / Demo
# ---------------------------------------------------------------------------

def _print_result(entry: dict) -> None:
    icon = "OK" if entry["status"] == "APROVADO" else "XX"
    print(f"  [{icon}]  {entry['codigo']:<22}  {entry['status']}")
    for err in entry["validacao"].get("errors", []):
        print(f"          -> {err}")
    if entry["status"] == "APROVADO":
        v = entry["validacao"]
        print(
            f"          -> {v['empresa_descricao']} | "
            f"{v['tipo_descricao']} | "
            f"{v['area_descricao']} | Nº {v['numero']}"
        )


_DEMO_CASES = [
    # (código,                    título,                                          responsável)
    ("HLD-PRO-RH-001",  "Processo de Onboarding de Novos Fornecedores",    "Vitor Steihogen"),
    ("HLD-PRC-COM-002",  "Procedimento de Qualificação Comercial",          "Vitor Steihogen"),
    ("G7-POL-FIN-001",   "Política de Pagamento a Fornecedores",            "Vitor Steihogen"),
    ("HLD-PRO-BPM-003",  "Processo de Revisão Anual de Maturidade BPMO",   "Vitor Steihogen"),
    ("EUN-PRC-TEC-004",  "Procedimento de Acesso a Sistemas Tecnológicos",  "Vitor Steihogen"),
    # --- casos inválidos para demonstrar rejeição ---
    ("XYZ-PRO-RH-001",   "Empresa inexistente no cadastro",                 "Analista Teste"),
    ("HLD-DOC-RH-001",   "Tipo de documento não padronizado",               "Analista Teste"),
    ("G7-PRO-MKT-001",   "Área fora do domínio definido",                   "Analista Teste"),
    ("HLD_PRO_RH_001",   "Separador incorreto (underscore)",                "Analista Teste"),
]


def main() -> None:
    print()
    print("=" * 62)
    print("  BPMO — Validador de Codificação de Documentos")
    print("  Grupo [Empresa]  |  Metodologia BPMO v1.0")
    print("=" * 62)

    log_path = DEFAULT_LOG_PATH
    for code, titulo, responsavel in _DEMO_CASES:
        entry = register_document(code, titulo, responsavel, log_path)
        _print_result(entry)

    log_data = _load_log(log_path)
    r = log_data["resumo"]
    print()
    print("  Resumo da sessão")
    print(f"  Total ........... {r['total']}")
    print(f"  Aprovados ....... {r['aprovados']}")
    print(f"  Rejeitados ...... {r['rejeitados']}")
    print()
    print(f"  Log de auditoria salvo em: {log_path.resolve()}")
    print("=" * 62)
    print()


if __name__ == "__main__":
    main()
