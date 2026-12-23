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
        resposta.raise_for_status
        dados = resposta.json()
    except requests.RequestException as erro:
        print(f"Erro ao consultar {cep_limpo}: {erro}")
        return None

    if dados.get("erro"):
        return None

    return dados


if __name__ == "__main__":
    for teste in ["60822-000", "01001000", "abc", "12345"]:
        valido, limpo = limpar_e_validar(teste)

        if not valido:
            print(f"{teste!r} -> CEP inválido")
            continue

        endereco = consultar_ViaCEP(limpo)
        if endereco is None:
            print(f"{teste!r} -> não encontrado ou erro na consulta")
        else:
            print(f"{teste!r} -> {endereco.get('logradouro')}, {endereco.get('bairro')}, {endereco.get('localidade')}/{endereco.get('uf')}")