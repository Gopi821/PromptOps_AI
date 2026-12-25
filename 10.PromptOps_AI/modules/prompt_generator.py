from utils.helpers import generate_response


def generate_prompt(task, role, tone, output_format):

    if not task.strip():
        return "Error: Task cannot be empty."

    if not role.strip():
        return "Error: Role cannot be empty."

    if not tone.strip():
        return "Error: Tone cannot be empty."

    if not output_format.strip():
        return "Error: Output format cannot be empty."

    instruction = f"""
    You are an expert Prompt Engineer.

    Create a clear, detailed, and effective AI prompt.

    Task: {task}
    Role: {role}
    Tone: {tone}
    Expected Output Format: {output_format}

    Requirements:
    1. Clearly define the AI's role.
    2. Explain the task.
    3. Include necessary instructions.
    4. Follow the requested output format.
    5. Avoid unnecessary information.

    Return only the final prompt.
    """

    return generate_response(instruction)