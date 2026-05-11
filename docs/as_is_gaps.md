# Análise AS-IS — Gaps do Processo de Onboarding de Fornecedores

**Código do processo:** HLD-PRO-COM-001  
**Metodologia:** Lean Waste Analysis  
**Analista:** Vitor Steihogen · Maio/2026

---

## Metodologia de análise

Os gaps foram identificados por meio de entrevistas com as áreas de Compras, Jurídico e Financeiro, combinadas com observação do fluxo real e mapeamento SIPOC. A categorização segue os **8 desperdícios Lean** (*8 Wastes — TIMWOODS*).

---

## Gap 1 — Espera (*Waiting*)

**Atividade afetada:** Aprovação do cadastro de fornecedor  
**Descrição:** O processo de aprovação ocorre via e-mail sequencial, sem prazo (SLA) definido entre as etapas. O time de Compras aguarda resposta do Jurídico que, por sua vez, aguarda o Financeiro — sem notificações automáticas ou escalação.

**Evidências coletadas:**
- Tempo médio entre submissão e aprovação final: **12 dias úteis**
- 70% dos atrasos ocorrem na etapa de validação jurídica
- Ausência de dashboard de acompanhamento de status

**Impacto:**
- Atraso no início de contratos e entregas
- Fornecedores novos percebem o processo como burocrático e lento
- Pressão sobre o time de Compras por atualizações manuais

**Causa-raiz (5 Porquês):**
1. O onboarding demora → porque não há prazo definido para aprovação
2. Não há prazo → porque não há workflow formalizado
3. Não há workflow → porque o processo nunca foi documentado como TO-BE
4. Não foi documentado → porque não havia BPMO estruturado no grupo
5. Não havia BPMO → **causa-raiz:** ausência de governança de processos (Estágio 1 — Inicial)

---

## Gap 2 — Processamento Excessivo (*Over-processing*)

**Atividade afetada:** Coleta e registro de dados do fornecedor  
**Descrição:** Os dados cadastrais do fornecedor (CNPJ, dados bancários, representante legal, endereço) são coletados e digitados em três sistemas diferentes: formulário em PDF por e-mail, planilha Excel do time de Compras e cadastro manual no ERP. Não há integração entre os sistemas.

**Evidências coletadas:**
- Retrabalho médio de **2,5 horas por fornecedor** cadastrado
- Taxa de inconsistência entre sistemas: ~25% dos registros
- Número médio de fornecedores cadastrados por mês: 8

**Impacto:**
- ~20 horas/mês de retrabalho improdutivo no time de Compras
- Divergência de dados entre sistemas gera erros em pagamentos
- Risco de compliance (LGPD) por dados duplicados sem controle de acesso

**Causa-raiz:**
- Ausência de fonte única de verdade (*single source of truth*) para dados de fornecedores
- Sistemas não integrados; cada área criou sua própria solução pontual

---

## Gap 3 — Defeitos (*Defects*)

**Atividade afetada:** Submissão de documentos na entrada do processo  
**Descrição:** Aproximadamente 40% dos formulários de cadastro chegam à etapa de análise com documentação incompleta ou inválida — certidões vencidas, campos obrigatórios em branco, CNPJ inativo.

**Evidências coletadas:**
- Taxa de rejeição na primeira análise: **40%**
- Média de 1,8 ciclos de correção por fornecedor rejeitado
- Tipos de defeito mais frequentes: certidão negativa de débitos vencida (55%), dados bancários incompletos (28%), CNPJ inativo (17%)

**Impacto:**
- Cada ciclo de correção adiciona ~3 dias úteis ao Cycle Time
- Carga adicional no time jurídico com re-análise de documentos
- Experiência negativa do fornecedor com o processo

**Causa-raiz:**
- Ausência de checklist estruturado entregue ao fornecedor antes da submissão
- Sem validação automática na entrada — o defeito só é detectado na análise

---

## Resumo dos gaps

| # | Desperdício Lean      | Atividade afetada                  | Impacto principal           | Prioridade GUT |
|---|-----------------------|------------------------------------|-----------------------------|----------------|
| 1 | Espera (Waiting)      | Aprovação do cadastro              | +7 dias no Cycle Time       | Alta           |
| 2 | Processamento excessivo | Coleta e registro de dados       | 20h/mês de retrabalho       | Alta           |
| 3 | Defeitos (Defects)    | Submissão de documentos            | 40% de taxa de rejeição     | Alta           |

Todos os três gaps foram priorizados como **Quick Win + Projeto Grande** na Matriz Esforço × Impacto e serão tratados no TO-BE.
