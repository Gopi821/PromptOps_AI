
from utils.helpers import generate_response


def advanced_prompt(task, technique, role="", output_format=""):

    if not task.strip():
        return "Error: Task cannot be empty."

    if technique == "Role-based":

        if not role.strip():
            return "Error: Please provide an AI role."

        prompt = f"""
        Act as {role}.

        Complete the following task:
        {task}

        Provide an accurate, clear and helpful response.
        """

    elif technique == "Structured Output":

        if not output_format.strip():
            return "Error: Please select an output format."

        prompt = f"""
        Complete the following task:
        {task}

        Return the response strictly in this format:
        {output_format}

        Follow the requested structure.
        Do not add unnecessary information.
        """

    elif technique == "Step-by-Step":

        prompt = f"""
        Complete the following task:
        {task}

        Break the task into logical steps.
        Explain the key steps clearly.
        Provide a concise summary of the result.
        Do not reveal private internal reasoning.
        """

    elif technique == "Beginner-Friendly":

        prompt = f"""
        Explain the following task for a complete beginner:

        {task}

        Use simple English and easy-to-understand words.
        Explain technical terms with examples.
        Include practical examples wherever useful.
        Avoid unnecessary complex terminology.
        """

    elif technique == "Example-Based":

        prompt = f"""
        Complete the following task:

        {task}

        Explain the concept using practical examples.
        Include at least two relevant examples.
        Explain how each example works.
        """

    elif technique == "Detailed Explanation":

        prompt = f"""
        Complete the following task:

        {task}

        Provide a detailed explanation.
        Cover important concepts and practical applications.
        Include relevant examples and a conclusion.
        """

    else:
        return "Error: Invalid prompting technique."

    return generate_response(prompt)
