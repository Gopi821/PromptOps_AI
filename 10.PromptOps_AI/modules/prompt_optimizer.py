from utils.helpers import generate_response


def optimize_prompt(original_prompt):

    if not original_prompt.strip():
        return "Error: Prompt cannot be empty."

    optimization_instruction = f"""
    You are an expert Prompt Engineer.

    Improve the following prompt.

    Original Prompt:
    {original_prompt}

    Optimization requirements:
    1. Make the instructions clear and specific.
    2. Define the AI's role.
    3. Remove ambiguity.
    4. Add useful context where necessary.
    5. Specify the expected output format.
    6. Keep the original objective unchanged.

    Return:
    1. Optimized Prompt
    2. Improvements Made
    """

    return generate_response(optimization_instruction)