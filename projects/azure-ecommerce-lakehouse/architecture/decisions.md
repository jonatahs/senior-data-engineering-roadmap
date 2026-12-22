# Decisões de arquitetura

As principais escolhas do projeto e o motivo de cada uma.

## 1. O mesmo e-commerce fictício na Azure e na AWS

**Decisão:** as duas implementações usam o mesmo cenário, as mesmas entidades e as mesmas métricas. Só a infraestrutura muda.

**Por quê:** permite comparar as duas nuvens de forma justa e reaproveitar o gerador e os contratos de dados.

## 2. Batch e streaming em caminhos separados

**Decisão:** o Azure Data Factory cuida dos arquivos batch. O Event Hubs com Spark Structured Streaming cuida dos eventos. Cada caminho grava em sua própria área da Bronze, e os dois se encontram na Silver e na Gold.

**Por quê:** os dois têm necessidades diferentes de disparo, latência, checkpoint, reprocessamento e tratamento de falhas.

**Status:** os caminhos até a Bronze estão implementados. Silver e Gold são o próximo passo.

## 3. Três ambientes com state isolado

**Decisão:** DEV, HML e PRD usam os mesmos módulos Terraform, e cada um tem seu próprio state remoto no Azure Blob Storage.

**Por quê:** os ambientes não divergem, e um `destroy` em um deles não afeta os outros.

**Custo aceito:** os ambientes não ficam ligados o tempo todo. São criados para estudo e destruídos depois. Detalhes no [README do Terraform](../terraform/README.md#design-decisions).

## 4. Dados sintéticos, pequenos e reproduzíveis

**Decisão:** um gerador em Python com semente fixa cria 970 registros batch e 645 eventos.

**Por quê:** é o suficiente para validar ingestão, relacionamentos e qualidade com baixo custo e sem dados pessoais reais.

**Limite:** o projeto não mede desempenho em grande volume.

## 5. Contrato de dados versionado e validado

**Decisão:** o formato dos arquivos e eventos fica em um [contrato versionado](../../../shared/data-contracts/README.md), verificado por um validador em Python localmente e no GitHub Actions.

**Por quê:** documentação sozinha não impede que os dados mudem de formato. O validador encontra a diferença antes da ingestão na nuvem.

**Alternativa descartada:** uma validação para cada nuvem, porque Azure e AWS poderiam divergir sem ninguém perceber.
