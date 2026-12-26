from openai import OpenAI
import os

def get_answer(question, context):
    llm = OpenAI(
        api_key=os.getenv("ROUTER_KEY"),
        base_url=os.getenv("ROUTER_BASE")
    )

    response = llm.chat.completions.create(
        model=os.getenv("ROUTER_MODEL"),
        messages=[
            {
                "role": "system",
                "content": "Answer only using the provided context. "
                            "If the answer is not present, say you don't know."
            },
            {
                "role": "user",
                "content": f"""
                Context:
                {context}
                
                Question:
                {question}
                """
            }
        ]
    )
    return response.choices[0].message.content
