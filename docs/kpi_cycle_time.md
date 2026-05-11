# KPI — Cycle Time de Onboarding de Fornecedor (CT-ONB)

**Processo:** HLD-PRO-COM-001 — Onboarding de Novos Fornecedores  
**Responsável pelo KPI:** Analista de Processos BPMO / Gestor de Compras  
**Versão:** 1.0 · Maio/2026

---

## Ficha do KPI

| Atributo             | Detalhamento                                                              |
|----------------------|---------------------------------------------------------------------------|
| **Nome**             | Cycle Time de Onboarding de Fornecedor                                    |
| **Sigla**            | CT-ONB                                                                    |
| **Tipo**             | Eficiência de Processo                                                    |
| **Unidade**          | Dias úteis                                                                |
| **Fórmula**          | Data aprovação final − Data de início do processo                         |
| **Baseline (AS-IS)** | 12 dias úteis (média — Jan a Mar/2026)                                    |
| **Meta (TO-BE)**     | ≤ 5 dias úteis                                                            |
| **Meta intermediária** | ≤ 8 dias úteis (90 dias após implantação do TO-BE)                     |
| **Frequência de medição** | Mensal                                                               |
| **Frequência de revisão** | Anual ou a cada mudança relevante de processo (diretriz BPMO)        |
| **Fonte de dados**   | Sistema de workflow (TO-BE) / Planilha de controle (AS-IS)                |
| **Dono do KPI**      | Gestor de Compras                                                         |
| **Guardião BPMO**    | Analista de Processos — Vitor Steihogen                                   |

---

## Decomposição por sub-etapa

Para diagnóstico granular, o CT-ONB é decomposto por etapa:

| Etapa                          | Responsável   | Tempo AS-IS | Meta TO-BE |
|--------------------------------|---------------|-------------|------------|
| Envio do formulário            | Fornecedor    | 0 dias      | 0 dias     |
| Validação automática de entrada | Sistema      | —           | < 1h       |
| Análise jurídica               | Jurídico      | 4 dias      | 1 dia      |
| Análise financeira             | Financeiro    | 3 dias      | 1 dia      |
| Aprovação da gestão            | Gestor Compras| 2 dias      | 1 dia      |
| Cadastro no ERP                | Compras/TI    | 3 dias      | < 2h (API) |
| **Total**                      |               | **12 dias** | **≤ 5 dias** |

---

## Como a automação reduz o CT-ONB

### Fluxo AS-IS (atual)
```
Fornecedor envia docs por e-mail
        ↓
Compras confere manualmente (1-2 dias)
        ↓
Encaminha para Jurídico por e-mail (sem SLA)
        ↓
Jurídico valida e responde (3-5 dias)
        ↓
Financeiro verifica dados bancários (2-4 dias)
        ↓
Gestor aprova manualmente (1-2 dias)
        ↓
Compras digita no ERP (1-3 dias)

Total: 8–18 dias úteis (média: 12)
```

### Fluxo TO-BE (automatizado)
```
Fornecedor preenche portal digital
        ↓
Validação automática (campos obrigatórios, CNPJ, docs) — imediato
        ↓
Workflow dispara tarefa para Jurídico com SLA de 24h
        ↓
Workflow dispara tarefa para Financeiro com SLA de 24h (paralelo)
        ↓
Sistema consolida validações e aciona aprovação gerencial — SLA 24h
        ↓
Aprovação aciona integração API → ERP cadastrado automaticamente

Total: 3–5 dias úteis (meta: ≤ 5)
```

### Alavancas de automação (por gap eliminado)

| Alavanca                         | Gap eliminado     | Redução no CT-ONB |
|----------------------------------|-------------------|-------------------|
| Validação automática na entrada  | Gap 3 — Defeitos  | ~3 dias           |
| Workflow com SLA e notificações  | Gap 1 — Espera    | ~4 dias           |
| Integração portal ↔ ERP via API  | Gap 2 — Retrabalho| ~2 dias           |
| **Total de redução estimada**    |                   | **~7 dias**       |

---

## Semáforo de acompanhamento

| Status   | Critério                     |
|----------|------------------------------|
| Verde    | CT-ONB ≤ 5 dias úteis        |
| Amarelo  | 5 < CT-ONB ≤ 8 dias úteis    |
| Vermelho | CT-ONB > 8 dias úteis        |

---

## Alinhamento com ISO 9001

O KPI CT-ONB atende ao requisito **9.1.1 — Monitoramento, medição, análise e avaliação** da ISO 9001:2015, que exige que a organização determine o que precisa ser monitorado e medido para demonstrar a conformidade e a eficácia do sistema de gestão.

A análise dos resultados do CT-ONB alimentará as **revisões pela direção** (requisito 9.3) e poderá gerar ações corretivas (requisito 10.2) quando o indicador estiver fora da meta.
