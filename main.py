import re


def classificar_reclamacao(texto: str, categorias: dict) -> list[str]:

    categorias_encontradas = []

    for categoria, palavras_chave in categorias.items():
        for palavra in palavras_chave:

            # \b garante que a palavra seja encontrada como uma palavra inteira
            pattern = rf"\b{re.escape(palavra)}\b"

            if re.search(pattern, texto, re.IGNORECASE):
                categorias_encontradas.append(categoria)
                break  # Se achou categoria, vai pra proxima

    return categorias_encontradas


if __name__ == "__main__":

    entrada = {
        "reclamacao": "Estou com problemas para acessar minha conta e o aplicativo está travando muito."
    }

    categorias_data = {
        "categorias": {
            "imobiliário": ["credito imobiliario", "casa", "apartamento"],
            "seguros": ["resgate", "capitalizacao", "socorro"],
            "cobrança": ["fatura", "cobranca", "valor", "indevido"],
            "acesso": ["acessar", "login", "senha"],
            "aplicativo": ["app", "aplicativo", "travando", "erro"],
            "fraude": ["fatura", "nao reconhece divida", "fraude"],
        }
    }

    resultado = classificar_reclamacao(
        entrada["reclamacao"], categorias_data["categorias"]
    )

    print(f"Reclamação: {entrada['reclamacao']}")
    print(f"Categorias Identificadas: {resultado}")
