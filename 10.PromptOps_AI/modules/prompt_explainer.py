from utils.helpers import generate_response


def explain_prompt(prompt):

    if not prompt.strip():
        return "Error: Prompt cannot be empty."

    explanation_instruction = f"""
    You are an expert Prompt Engineering Teacher.

    Explain the following prompt in simple language.

    PROMPT:
    {prompt}

    Provide the explanation using these sections:

    1. Main Purpose:
       What is this prompt asking the AI to do?

    2. Role:
       What role is assigned to the AI?

    3. Instructions:
       What instructions must the AI follow?

    4. Prompting Techniques:
       Identify techniques such as zero-shot, few-shot,
       role-based prompting, chain-of-thought,
       or structured output prompting.
       Only identify techniques that are actually present.

    5. Strengths:
       What makes this prompt effective?

    6. Weaknesses:
       What is missing or unclear?

    7. Improvement Suggestions:
       How can this prompt be improved?

    Explain everything in beginner-friendly language.
    Do not invent techniques that are not present.
    """

    return generate_response(explanation_instruction)