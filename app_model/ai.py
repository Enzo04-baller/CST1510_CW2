
from groq import Groq, GroqError

AI_PROVIDER = "groq"
AI_MODEL = "openai/gpt-oss-120b"

SYSTEM_PROMPT = (
    "You are a careful COVID-19 data assistant. "
    "Answer questions using only the provided dataset. "
    "This is historical data, not live data. "
    "If the answer is unavailable, say so. "
    "Do not invent statistics. "
    "Do not provide personal medical advice. "
    "Keep answers clear and concise."
)


def build_data_summary(df):
    """Prepare COVID-19 data for the AI."""

    return (
        f"The dataset has {len(df)} rows.\n"
        f"Columns: {', '.join(df.columns)}\n\n"
        + df.to_csv(index=False)
    )


def make_client(api_key):
    """Create the Groq AI client."""

    return Groq(api_key=api_key)


def ask_ai(question, df, api_key=None, history=None, client=None):
    """Ask a question about the COVID-19 dataset."""

    if client is None:
        if not api_key:
            return "No API key found."

        client = make_client(api_key)

    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "system", "content": build_data_summary(df)}
    ]

    messages += history or []

    messages.append({
        "role": "user",
        "content": question
    })

    try:
        response = client.chat.completions.create(
            model=AI_MODEL,
            messages=messages,
            temperature=0.2
        )

        return response.choices[0].message.content

    except GroqError as e:
        print(type(e).__name__)
        print("Status code:", getattr(e, "status_code", None))
        return "The AI service is unavailable. Please try again."