def limpar_e_validar(cep: str) -> tuple[bool, str]:
    cep_limpo = "".join(caractere for caractere in cep if caractere.isdigit())
    if len(cep_limpo) != 8:
        return False, cep_limpo
    return True, cep_limpo

if __name__ == "__main__":
    for teste in ["60822-000", "01001000", "abc", "12345"]:
        valido, limpo = limpar_e_validar(teste)
        print(f"entrada = {teste!r} -> valido = {valido}, limpo = {limpo!r}")