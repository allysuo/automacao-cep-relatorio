# Automação de Consulta de CEP e Relatórios (CLI)

Ferramenta CLI em Python para limpar, validar e consultar CEPs na API pública do [ViaCEP](https://viacep.com.br/), exportando os resultados em **JSON** e **CSV** (compatível com Excel).

## Funcionalidades

* Limpeza e validação de CEPs (extração de dígitos e verificação de 8 caracteres).
* Consulta HTTP com `requests`, `timeout` e tratamento de erros de rede/CEPs inexistentes.
* Leitura em lote a partir de `ceps.txt` (ignorando linhas vazias).
* Criação automática da pasta `saida/` com `pathlib`.
* Exportação para `saida/resultado.json` (UTF-8 indentado) e `saida/resultado.csv` (`utf-8-sig` e separador `;`).

## Estrutura do projeto

```text
automacao-cep-relatorio/
├── .gitignore
├── ceps.txt
├── main.py
└── saida/              # gerado na execução (ignorado pelo Git)
    ├── resultado.json
    └── resultado.csv
```

## Requisitos e instalação

```powershell
python -m pip install requests
```

## Como usar

1. Adiciona um CEP por linha em `ceps.txt`:

```text
01001000
60822-000
99999-999
abc
12345
```

2. Executa o script:

```powershell
python main.py
```

3. Confere os relatórios gerados em `saida/resultado.json` e `saida/resultado.csv`.

## Campos do relatório

* `entrada`: valor original lido de `ceps.txt`.
* `cep_limpo`: apenas os dígitos extraídos.
* `valido`: `true`/`false` após a validação de 8 dígitos.
* `encontrado`: `true`/`false` conforme o retorno do ViaCEP.
* `logradouro`, `bairro`, `localidade`, `uf`: dados retornados pela API (quando encontrados).
* `erro`: motivo da falha (ex.: `CEP inválido` ou `Não encontrado ou falha na API`).
