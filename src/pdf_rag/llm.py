from openai import OpenAI
import os

def get_answer(question, context):
    llm = OpenAI(
        api_key=os.environ("9router_key"),
        base_url=os.environ("9router_base")
    )

    response = llm.chat.completions.create(
        model=os.environ("9router_model"),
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
