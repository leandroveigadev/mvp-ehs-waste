# Regras do projeto

Estas regras valem para qualquer agente ou pessoa que contribua com este repositório.

## Dados
- Os dados são sempre simulados e genéricos.
- Nunca incluir dados reais de empresas (nomes, CNPJs, contratos, manifestos reais, valores reais).
- Os dados de exemplo são gerados por `src/database/seed_data.py`; o banco `.db` não é versionado.

## Custo
- Custo zero: usar apenas ferramentas, bibliotecas e serviços gratuitos. Não adicionar dependências pagas nem serviços que exijam cartão.

## Fluxo de trabalho
- Nunca commitar direto na `main`: criar uma branch nova para cada mudança.
- Toda mudança entra por Pull Request.
- O merge só acontece com aprovação do Leandro. Agentes não fazem merge.
- O CI (testes) precisa estar verde antes de pedir a aprovação.

## Qualidade
- Regras de negócio ficam em `src/core/analyzer.py` como funções puras, com testes em `tests/`.
- Rodar `python -m pytest` antes de abrir ou atualizar um PR.
- Dependências diretas ficam em `requirements.txt` (execução) e `requirements-dev.txt` (testes), com faixas de versão, sem fixar versões exatas.
