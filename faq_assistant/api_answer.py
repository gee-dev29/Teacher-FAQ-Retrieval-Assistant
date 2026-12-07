import os

API_KEY = os.environ.get("ANTHROPIC_API_KEY")

PROMPT_TEMPLATE = """You are helping a teacher find a policy answer.
Only use the passage below. Do not add any information that is not in it.
If the passage does not actually answer the question, say so instead of guessing.

Passage:
{passage}

Question: {question}

Answer in one or two short sentences, using only the passage above."""


def get_api_answer(question: str, passage: str) -> str:
    if not API_KEY:
        return passage

    import anthropic

    client = anthropic.Anthropic(api_key=API_KEY)
    prompt = PROMPT_TEMPLATE.format(passage=passage, question=question)

    try:
        message = client.messages.create(
            model="claude-haiku-5-5",
            max_tokens=200,
            messages=[{"role": "user", "content": prompt}],
        )
        for block in message.content:
            if isinstance(block, anthropic.types.TextBlock):
                return block.text.strip()
        return passage
    except Exception:
        return passage
