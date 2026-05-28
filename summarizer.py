import ollama

def summarize_judgment(text):

    prompt = f"""
    Summarize the following Ugandan court judgment into a concise 2-page legal brief.

    Structure:
    1. Case Overview
    2. Facts
    3. Legal Issues
    4. Court Decision
    5. Legal Principles
    6. Final Orders

    Judgment:
    {text[:12000]}
    """

    response = ollama.chat(
        model='llama3',
        messages=[
            {
                'role': 'user',
                'content': prompt
            }
        ]
    )

    return response['message']['content']