# Ingestão batch — Azure

**Implementado em DEV:** CSV sintéticos → Azure Data Factory (Copy activity) → ADLS Gen2.

- Arquitetura e fluxo: [batch-flow.md](../../architecture/batch-flow.md)
- Evidências: [evidence/batch](../../evidence/README.md#batch--batch)

## Próximos itens a documentar

- Exportar aqui a definição do pipeline ADF (JSON/ARM).
- Estratégia incremental (watermark), idempotência, retries, reconciliação e reprocessamento.
