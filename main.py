import csv
import json
from pathlib import Path
import requests

'''
Valida o CEP obtido, "cola" os dígitos(números) e, se seu tamanho for diferente de 8, retorna False e o CEP atualizado (colado para número e vazio para não-números)
'''
def limpar_e_validar(cep: str) -> tuple[bool, str]:
    cep_limpo = "".join(caractere for caractere in cep if caractere.isdigit())
    if len(cep_limpo) != 8:
        return False, cep_limpo
    return True, cep_limpo

'''
Define a url da API que será utilizada e coloca a variável "cep_limpo", pois ela que será analisada.
Abre o try para capturar erros sem derrubar o programa inteiro, faz uma requisição com limite de 10s para a API responder. Se o servidor dervolver um erro HTTP, dispara uma exceção automaticamente.
Converte o corpo JSON retornado pelo ViaCEP em um dicionário python.
Trata as exceções de CEPs inexistentes e mostra o erro, se houver.
'''
def consultar_ViaCEP(cep_limpo: str) -> dict | None:
    url = f"https://viacep.com.br/ws/{cep_limpo}/json/"

    try:
        resposta = requests.get(url, timeout=10)
        resposta.raise_for_status()
        dados = resposta.json()
    except requests.RequestException as erro:
        print(f"Erro ao consultar {cep_limpo}: {erro}")
        return None

    if dados.get("erro"):
        return None

    return dados


def ler_ceps(caminho: Path) -> list[str]:
    if not caminho.exists():
        return []
    linhas = caminho.read_text(encoding="utf-8").splitlines()
    return [linha.strip() for linha in linhas if linha.strip()]


def salvar_json(registros: list[dict], caminho: Path) -> None:
    caminho.parent.mkdir(parents=True, exist_ok=True)
    caminho.write_text(
        json.dumps(registros, ensure_ascii=False, indent=2), encoding="utf8"
    )

def salvar_csv(registros: list[dict], caminho: Path) -> None:
    caminho.parent.mkdir(parents=True, exist_ok=True)
    campos = [
        "entrada",
        "cep_limpo",
        "valido",
        "encontrado",
        "logradouro",
        "bairro",
        "localidade",
        "uf",
        "erro",
    ]
    with caminho.open("w", newline="", encoding="utf-8-sig") as arquivo:
        escritor = csv.DictWriter(arquivo, fieldnames=campos, delimiter=";")
        escritor.writeheader()
        escritor.writerows(registros)
        
def main() -> None:
    entrada_path = Path("ceps.txt")
    ceps = ler_ceps(entrada_path)

    if not ceps:
        print("Nenhum CEP encontrado em ceps.txt")
        return

    registros: list[dict] = []
    for cep in ceps:
        valido, limpo = limpar_e_validar(cep)
        if not valido:
            registros.append({
                "entrada": cep,
                "cep_limpo": limpo,
                "valido": False,
                "encontrado": False,
                "logradouro": "",
                "bairro": "",
                "localidade": "",
                "uf": "",
                "erro": "CEP inválido",
            })
            continue

        endereco = consultar_ViaCEP(limpo)
        if endereco is None:
            registros.append({
                "entrada": cep,
                "cep_limpo": limpo,
                "valido": True,
                "encontrado": False,
                "logradouro": "",
                "bairro": "",
                "localidade": "",
                "uf": "",
                "erro": "Não encontrado ou falha na API",
            })
            continue

        registros.append({
            "entrada": cep,
            "cep_limpo": limpo,
            "valido": True,
            "encontrado": True,
            "logradouro": endereco.get("logradouro", ""),
            "bairro": endereco.get("bairro", ""),
            "localidade": endereco.get("localidade", ""),
            "uf": endereco.get("uf", ""),
            "erro": "",
            })

    salvar_json(registros, Path("saida/resultado.json"))
    salvar_csv(registros, Path("saida/resultado.csv"))
    print(f"Processados {len(registros)} CEPs. Arquivos gerados em saida/.")

if __name__ == "__main__":
    main()