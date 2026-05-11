# BPMO — Estudo de Caso: Onboarding de Novos Fornecedores

![CI](https://github.com/<seu-usuario>/bpmo-onboarding-fornecedores/actions/workflows/ci.yml/badge.svg)
![Python](https://img.shields.io/badge/python-3.9%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)

**Grupo [Empresa] · BPM Office**
Responsável: Vitor Steihogen · Versão 1.0 · Maio/2026

---

## Sobre este repositório

Este repositório documenta a aplicação da **Metodologia BPMO do Grupo [Empresa]** ao processo de **Onboarding de Novos Fornecedores**, cobrindo todas as 7 fases — do diagnóstico AS-IS até a governança contínua alinhada à **ISO 9001**.

O projeto inclui:

- Análise dos gaps do processo atual com terminologia **Lean**
- Proposta de KPI de **Cycle Time** e estratégia de automação
- Script Python de **validação do padrão de codificação de documentos** com geração de log de auditoria JSON
- Checklist de entrega e diretrizes de governança

---

## Contexto estratégico

O Grupo [Empresa] opera atualmente no **Estágio 1 (Inicial)** do modelo de maturidade BPMMM. O objetivo deste projeto é elevar o processo de Onboarding de Fornecedores ao **Estágio 3 (Padronizado)**, criando uma base sólida para evoluir ao Estágio 4 (Previsível) com controle data-driven.

| Estágio | Nome         | Característica principal                              |
|---------|--------------|-------------------------------------------------------|
| 1       | Inicial      | Ad hoc, dependente de pessoas, sem padrão             |
| 2       | Gerenciado   | Controlado pontualmente, sem visibilidade sistêmica   |
| **3**   | **Padronizado** | **Fluxos documentados, RACI definido, KPIs ativos** |
| 4       | Previsível   | Automações, dashboards, decisão baseada em dados      |
| 5       | Inovador     | Melhoria contínua, benchmarking e inovação estratégica|

---

## 1. Diagnóstico AS-IS — Gaps identificados (Lean)

Três desperdícios (*wastes*) críticos encontrados no processo atual de onboarding de fornecedores:

### Gap 1 — Espera (*Waiting*)
**Descrição:** A aprovação de cadastro de fornecedor depende de validação manual por e-mail com múltiplos revisores sem prazo definido.  
**Impacto:** Atraso médio de 8–12 dias úteis no ciclo de onboarding, travando contratos e cronogramas de entrega.  
**Causa-raiz:** Ausência de workflow automatizado e de SLA formal para cada etapa de aprovação.

### Gap 2 — Processamento Excessivo (*Over-processing*)
**Descrição:** Os dados do fornecedor (CNPJ, dados bancários, contato) são coletados e revalidados em três sistemas distintos (formulário Web, planilha Excel e ERP) sem integração.  
**Impacto:** Retrabalho estimado de 2–3 horas por fornecedor cadastrado, além de risco de inconsistência entre bases.  
**Causa-raiz:** Falta de fonte única de verdade (*single source of truth*) para dados de fornecedores.

### Gap 3 — Defeitos (*Defects*)
**Descrição:** Aproximadamente 40% dos cadastros chegam à etapa de aprovação com documentação incompleta (certidões vencidas, campos obrigatórios em branco).  
**Impacto:** Reenvio e re-análise elevam o tempo de ciclo e geram retrabalho no time de Compras e Jurídico.  
**Causa-raiz:** Ausência de checklist estruturado e validação automática na entrada do processo.

---

## 2. KPI de Cycle Time e Automação

### KPI Principal

| Atributo       | Detalhamento                                                                 |
|----------------|-----------------------------------------------------------------------------|
| **Nome**       | Cycle Time de Onboarding de Fornecedor (CT-ONB)                             |
| **Fórmula**    | Data de aprovação final − Data de início do processo (dias úteis)           |
| **Meta AS-IS** | 12 dias úteis (média atual)                                                  |
| **Meta TO-BE** | ≤ 5 dias úteis                                                               |
| **Frequência** | Mensal (revisão anual conforme diretriz BPMO)                               |
| **Dono**       | Analista de Processos BPMO / Gestor de Compras                              |

### Como a automação reduz o CT-ONB

```
AS-IS  →  Formulário manual → E-mail para revisores → Planilha → Aprovação → ERP
          [~12 dias úteis]

TO-BE  →  Portal digital → Validação automática → Workflow com SLA → ERP via integração
          [≤ 5 dias úteis]
```

**Alavancas de automação:**

1. **Validação na entrada:** Formulário digital que bloqueia submissões com campos obrigatórios vazios ou documentos vencidos (elimina Gap 3 — Defeitos).
2. **Workflow com SLA:** Notificação automática ao revisor com prazo máximo de 48h; escalonamento automático ao gestor em caso de inatividade (elimina Gap 1 — Espera).
3. **Integração de sistemas:** API entre o portal de onboarding e o ERP elimina reentrada de dados (elimina Gap 2 — Processamento Excessivo).

**Impacto esperado no KPI:** redução de **~58%** no Cycle Time (12 → 5 dias úteis), com melhoria direta no nível de maturidade de processo (Estágio 2 → 3).

---

## 3. Script de Validação de Documentos

O script `src/validador_documentos.py` valida o **Padrão de Codificação BPMO** e registra cada operação em log JSON para auditoria.

### Padrão de codificação

```
EMPRESA - TIPO - ÁREA - NNN
   HLD  -  PRO -  RH  - 001
```

| Dimensão | Siglas válidas                  |
|----------|---------------------------------|
| Empresa  | `HLD` · `G7` · `EUN`            |
| Tipo     | `PRO` · `PRC` · `POL`           |
| Área     | `RH` · `FIN` · `TEC` · `COM` · `PSV` · `BPM` |

### Como executar

```bash
# 1. Clone o repositório
git clone https://github.com/<seu-usuario>/bpmo-onboarding-fornecedores.git
cd bpmo-onboarding-fornecedores

# 2. (Opcional) Crie um ambiente virtual
python -m venv .venv
source .venv/bin/activate   # Linux/Mac
.venv\Scripts\activate      # Windows

# 3. Execute o validador (sem dependências externas)
python src/validador_documentos.py
```

### Como rodar os testes

```bash
# Todos os testes (24 casos)
python -m unittest discover -s tests -v
```

### Exemplo de saída

```
==============================================================
  BPMO — Validador de Codificação de Documentos
  Grupo [Empresa]  |  Metodologia BPMO v1.0
==============================================================
  [OK]  HLD-PRO-RH-001         APROVADO
          -> Holding [Empresa] | Processo | Recursos Humanos | Nº 001
  [OK]  G7-POL-FIN-001         APROVADO
          -> G7 Assessoria | Política | Financeiro | Nº 001
  [XX]  XYZ-PRO-RH-001         REJEITADO
          -> Empresa 'XYZ' não reconhecida. Valores aceitos: EUN, G7, HLD

  Resumo da sessão
  Total ...........  9
  Aprovados .......  5
  Rejeitados ......  4

  Log de auditoria salvo em: logs/auditoria.json
==============================================================
```

### Estrutura do log de auditoria (`logs/auditoria.json`)

```json
{
  "projeto": "BPMO — Onboarding de Fornecedores | Grupo [Empresa]",
  "resumo": { "total": 9, "aprovados": 5, "rejeitados": 4 },
  "registros": [
    {
      "id": "REG-20260511143022",
      "codigo": "HLD-PRO-RH-001",
      "titulo": "Processo de Onboarding de Novos Fornecedores",
      "responsavel": "Vitor Steihogen",
      "timestamp": "2026-05-11T14:30:22.441",
      "status": "APROVADO",
      "validacao": { "valid": true, "errors": [] }
    }
  ]
}
```

---

## 4. Estrutura do repositório

```
bpmo-onboarding-fornecedores/
├── src/
│   └── validador_documentos.py   # Validador + gerador de log de auditoria
├── docs/
│   ├── as_is_gaps.md             # Análise detalhada dos gaps Lean
│   ├── kpi_cycle_time.md         # Especificação completa do KPI CT-ONB
│   └── checklist_entrega.md      # Checklist das 7 fases BPMO
├── data/
│   └── exemplo_registro.json     # Payload de exemplo para integração
├── logs/
│   └── auditoria.json            # Gerado automaticamente pelo script
├── .gitignore
├── requirements.txt
└── README.md
```

---

## 5. Governança e ISO 9001

Este projeto foi estruturado em alinhamento com os requisitos da **ISO 9001:2015**, meta de certificação do Grupo [Empresa] para **2026/2027**. Os pontos de aderência incluem:

| Requisito ISO 9001          | Implementação neste projeto                              |
|-----------------------------|----------------------------------------------------------|
| **4.4 — Processos do SGQ**  | Mapeamento AS-IS e TO-BE com BPMN documentado            |
| **7.5 — Informação documentada** | Padrão de codificação + Matriz de Documentos centralizada |
| **8.4 — Controle de processos externos** | Processo de qualificação e onboarding de fornecedores |
| **9.1 — Monitoramento e medição** | KPI CT-ONB com frequência e dono definidos            |
| **10.2 — Não conformidade e ação corretiva** | Log de auditoria JSON com rastreabilidade completa |

### Ciclo de governança (Fase 7 da Metodologia BPMO)

- **Guardião do processo:** Analista de Compras designado na área
- **Revisão do KPI:** Anual ou a cada mudança de processo
- **Reavaliação de maturidade (BPMMM):** Após implantação do TO-BE
- **Aprovação de alterações:** Diretor de Operações ou CEO (conforme diretriz BPMO)

---

## Referências

- **Metodologia BPMO — Grupo [Empresa]** v1.0 (Abril/2026) — Vitor Steihogen
- **ABPMP CBOK v4.0** — Association of Business Process Management Professionals
- **ISO 9001:2015** — Sistemas de Gestão da Qualidade
- **Lean Thinking** — Womack & Jones: identificação e eliminação de desperdícios

---

*Grupo [Empresa] · Av. Copacabana, 268, Sala 701, Alphaville — Barueri/SP*
