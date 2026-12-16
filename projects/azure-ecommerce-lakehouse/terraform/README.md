# Terraform — ambiente DEV

A configuração Terraform usada atualmente está no diretório [terraform-az-dev](../../../terraform-az-dev/). Este diretório de documentação registra o procedimento operacional; não é uma cópia da infraestrutura.

## Antes de aplicar ou destruir

1. Confirmar subscription e contexto Azure CLI.
2. Confirmar diretório e variáveis esperadas.
3. Executar `terraform plan` ou `terraform plan -destroy`.
4. Revisar cada recurso listado.
5. Só então executar apply/destroy.

## State e arquivos locais

O Terraform state é essencial para gerenciar recursos existentes. Não apagar, editar manualmente ou versionar `terraform.tfstate`, backups, planos ou arquivos de variáveis sensíveis.

## Pausa

1. Interromper a query de streaming no Databricks.
2. Encerrar o cluster.
3. Avaliar quais recursos precisam ser destruídos para evitar custos.
4. Revisar o plano de destruição antes de executar.

## Retomada

1. Validar autenticação, diretório, configuração e state.
2. Executar e revisar `terraform plan`.
3. Aplicar somente após confirmar o plano.
4. Se Event Hubs for recriado, gerar novas connection strings das políticas SAS Producer/Consumer e atualizar os valores no Secret Scope.
5. Iniciar cluster, executar Consumer e depois Producer.

O Secret Scope e os notebooks podem sobreviver à destruição dos recursos Azure gerenciados pelo Terraform, pois não são administrados por essa configuração. As connection strings antigas deixam de funcionar se o namespace/chaves SAS forem recriados. Se o workspace Databricks for removido, não presumir que os secrets persistam.
