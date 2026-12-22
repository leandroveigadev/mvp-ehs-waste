# EHS Waste Control

Painel gerencial para acompanhar Manifestos de Transporte de Resíduos (MTRs) e o custo de frete de resíduos perigosos (Classe I) em indústrias químicas e de manufatura.

> Todos os dados são **simulados e genéricos**, gerados localmente para demonstração.

![Painel gerencial em execução](docs/painel.png)

## O problema

O controle manual de MTRs costuma resultar em multas por perda de prazo e em fretes pouco eficientes. Este projeto cruza os dados de emissão dos manifestos com o custo de frete para mostrar, em um só lugar, o que exige ação imediata e quanto o transporte está custando por tonelada.

## Funcionalidades

- **Alerta de conformidade:** destaca MTRs com status "Em Transporte" há mais de 7 dias, com risco de autuação (FEPAM/IBAMA).
- **Custo por tonelada:** calcula o custo médio de frete (custo total ÷ toneladas totais) como base para comparar rotas e destinações.
- **Painel interativo:** indicadores, tabela de alertas e visão geral dos manifestos em uma página web.
- **Relatório em terminal:** o mesmo diagnóstico pode ser executado por linha de comando.

## Tecnologias

- Python 3.12 ou superior
- Pandas para o processamento dos dados
- SQLAlchemy e SQLite para o armazenamento
- Streamlit para o painel web
- Pytest e GitHub Actions para testes automatizados

## Como executar

Pré-requisito: Python 3.12 ou superior e Git. Os comandos abaixo foram testados no Windows com Python 3.15.

1. Clone o repositório e entre na pasta:

   ```bash
   git clone https://github.com/leandroveigadev/mvp-ehs-waste.git
   cd mvp-ehs-waste
   ```

2. Crie e ative um ambiente virtual:

   ```bash
   python -m venv .venv
   # Windows (PowerShell)
   .venv\Scripts\Activate.ps1
   # Linux/macOS
   source .venv/bin/activate
   ```

3. Instale as dependências:

   ```bash
   pip install -r requirements.txt
   ```

4. Gere os dados simulados (cria o banco SQLite com 500 MTRs):

   ```bash
   cd src
   python database/seed_data.py
   ```

5. Suba o painel (ainda dentro da pasta `src`):

   ```bash
   streamlit run app.py
   ```

   O painel abre em <http://localhost:8501>.

Para ver o relatório em terminal, execute `python core/analyzer.py` dentro da pasta `src`.

## Testes

```bash
pip install -r requirements-dev.txt
python -m pytest
```

Os testes cobrem as regras principais: alerta para MTR em transporte há mais de 7 dias, ausência de alerta para manifestos entregues e o cálculo do custo por tonelada. Eles rodam automaticamente a cada Pull Request e a cada push na `main`.

## Configuração do VS Code

Para o editor reconhecer as dependências e os módulos do projeto (sem avisos de "import não resolvido"):

1. Crie o ambiente virtual `.venv` e instale as dependências, conforme os passos 2 e 3 acima (para desenvolvimento, instale também `requirements-dev.txt`).
2. Abra a paleta de comandos (`Ctrl+Shift+P`) e execute **Python: Select Interpreter**.
3. Escolha o interpretador `.venv` da pasta do projeto (`.\.venv\Scripts\python.exe` no Windows, `./.venv/bin/python` no Linux/macOS).
4. Se os avisos persistirem, execute **Developer: Reload Window**.

O arquivo `.vscode/settings.json` já aponta para o `.venv` e inclui a pasta `src` na análise de código. A pasta `.venv` não é versionada.

## Estrutura

```
src/
  app.py                 Painel Streamlit
  core/analyzer.py       Regras de negócio (alertas e custo por tonelada)
  database/seed_data.py  Geração dos dados simulados
tests/                   Testes automatizados
```
