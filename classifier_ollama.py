import json

import ollama


def classificar_reclamacao(texto: str) -> dict:
    """
    Classifica uma reclamação utilizando o modelo llama3 via Ollama local.
    Utiliza Prompt Engineering para garantir classificação em categorias específicas
    e saída estruturada em JSON.
    """
    categorias_permitidas = [
        "imobiliário",
        "seguros",
        "cobrança",
        "acesso",
        "aplicativo",
        "fraude",
    ]

    prompt = f"""
    Você é um especialista em classificação de reclamações de clientes.
    Analise o texto da reclamação fornecido e classifique-o em EXATAMENTE UMA das seguintes categorias:
    {categorias_permitidas}

    REGRAS CRÍTICAS:
    1. Escolha a categoria que melhor representa o problema principal.
    2. Retorne APENAS um objeto JSON válido.
    3. O JSON deve conter exclusivamente a chave "categoria".

    Texto da reclamação: "{texto}"
    """

    try:
        # Chamada ao Ollama utilizando o parâmetro format='json' para forçar schema estruturado
        response = ollama.chat(
            model="llama3",
            messages=[
                {
                    "role": "user",
                    "content": prompt,
                },
            ],
            format="json",
            options={
                "temperature": 0  # Garantir determinismo para classificação
            },
        )

        # Extração e parse do conteúdo da resposta
        conteudo = response.get("message", {}).get("content", "")
        resultado = json.loads(conteudo)

        # Validação básica da categoria retornada
        if resultado.get("categoria") not in categorias_permitidas:
            # Fallback ou log caso o modelo invente uma categoria fora da lista
            print(
                f"Aviso: Modelo retornou categoria fora da lista: {resultado.get('categoria')}"
            )

        return resultado

    except json.JSONDecodeError as e:
        return {
            "error": "Falha ao processar resposta JSON do modelo",
            "details": str(e),
        }
    except Exception as e:
        return {"error": "Erro na comunicação com Ollama", "details": str(e)}


if __name__ == "__main__":
    # Texto de teste conforme requisito
    reclamacao_teste = "Estou com problemas para acessar minha conta e o aplicativo está travando muito."

    print(f"Processando reclamação: {reclamacao_teste}")
    print("-" * 50)

    resultado = classificar_reclamacao(reclamacao_teste)

    # Exibição do resultado formatado
    print(json.dumps(resultado, indent=4, ensure_ascii=False))
