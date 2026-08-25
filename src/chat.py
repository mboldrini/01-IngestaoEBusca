import os
import sys

sys.path.insert(0, os.path.dirname(__file__))

from dotenv import load_dotenv
from search import search

load_dotenv()

PROVIDER = os.getenv("PROVIDER", "openai").lower()

PROMPT_TEMPLATE = """CONTEXTO:
{context}

REGRAS:
- Responda somente com base no CONTEXTO.
- Se a informação não estiver explicitamente no CONTEXTO, responda:
  "Não tenho informações necessárias para responder sua pergunta."
- Nunca invente ou use conhecimento externo.
- Nunca produza opiniões ou interpretações além do que está escrito.

EXEMPLOS DE PERGUNTAS FORA DO CONTEXTO:
Pergunta: "Qual é a capital da França?"
Resposta: "Não tenho informações necessárias para responder sua pergunta."

Pergunta: "Quantos clientes temos em 2024?"
Resposta: "Não tenho informações necessárias para responder sua pergunta."

Pergunta: "Você acha isso bom ou ruim?"
Resposta: "Não tenho informações necessárias para responder sua pergunta."

PERGUNTA DO USUÁRIO:
{question}

RESPONDA A "PERGUNTA DO USUÁRIO\""""


def get_llm():
    if PROVIDER == "gemini":
        from langchain_google_genai import ChatGoogleGenerativeAI

        model = os.getenv("GEMINI_MODEL", "gemini-2.5-flash-lite")
        return ChatGoogleGenerativeAI(model=model)
    from langchain_openai import ChatOpenAI

    model = os.getenv("OPENAI_MODEL", "gpt-5-nano")
    return ChatOpenAI(model=model)


def ask(question: str) -> str:
    results = search(question, k=10)
    context = "\n\n".join(doc.page_content for doc, _ in results)
    prompt = PROMPT_TEMPLATE.format(context=context, question=question)
    response = get_llm().invoke(prompt)
    return response.content


def main():
    print("Chat iniciado. Digite 'sair' para encerrar.\n")
    while True:
        try:
            question = input("PERGUNTA: ").strip()
        except (KeyboardInterrupt, EOFError):
            break
        if question.lower() in ("sair", "exit", "quit"):
            break
        if not question:
            continue
        answer = ask(question)
        print(f"RESPOSTA: {answer}\n")


if __name__ == "__main__":
    main()
