from utils.helpers import generate_response


def compare_prompts(prompt_a, prompt_b):

    if not prompt_a.strip():
        return "Error: Prompt A cannot be empty."

    if not prompt_b.strip():
        return "Error: Prompt B cannot be empty."

    response_a = generate_response(prompt_a)
    response_b = generate_response(prompt_b)

    if response_a.startswith("Error generating response:"):
        return f"Prompt A failed: {response_a}"

    if response_b.startswith("Error generating response:"):
        return f"Prompt B failed: {response_b}"

    comparison_prompt = f"""
    You are an expert AI Prompt Evaluator.

    Compare these two prompts and their responses.

    PROMPT A:
    {prompt_a}

    RESPONSE A:
    {response_a}

    PROMPT B:
    {prompt_b}

    RESPONSE B:
    {response_b}

    Evaluate both using:
    1. Relevance
    2. Clarity
    3. Accuracy
    4. Instruction Following

    Give individual scores out of 10.

    Provide:
    - Comparison table
    - Overall scores
    - Final winner with reasons
    - Suggestions for improvement

    Be fair and objective.
    """

    return generate_response(comparison_prompt)