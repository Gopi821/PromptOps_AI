from utils.helpers import generate_response


def score_prompt(prompt):

    if not prompt.strip():
        return "Error: Prompt cannot be empty."

    evaluation_prompt = f"""
    You are an expert Prompt Engineering Evaluator.

    Evaluate the quality of the following prompt.

    PROMPT:
    {prompt}

    Evaluate these five criteria:

    1. Clarity: Is the instruction easy to understand?
    2. Specificity: Is the task clearly defined?
    3. Context: Does the prompt provide sufficient background?
    4. Role Definition: Does it define the AI's role?
    5. Output Format: Does it specify the expected response format?

    Give each criterion a score out of 10.

    Calculate the overall score as the average
    of the five individual scores.

    Also provide:
    - Strengths of the prompt
    - Weaknesses of the prompt
    - Suggestions to improve the prompt
    - An improved version of the original prompt

    Return the result in a clear, structured format.
    """

    return generate_response(evaluation_prompt)