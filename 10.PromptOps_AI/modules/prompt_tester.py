from utils.helpers import generate_response


def test_prompt(task, technique):

    if not task.strip():
        return "Error: Task cannot be empty."

    if technique == "zero-shot":

        prompt = f"""
        Complete the following task without examples.

        Task:
        {task}
        """

    elif technique == "one-shot":

        prompt = f"""
        Learn from this example.

        Example:
        Input: I love this product.
        Output: Positive

        Now complete this task:
        {task}
        """

    elif technique == "few-shot":

        prompt = f"""
        Learn from these examples.

        Example 1:
        Input: I love this product.
        Output: Positive

        Example 2:
        Input: This product is terrible.
        Output: Negative

        Example 3:
        Input: The product is okay.
        Output: Neutral

        Now complete this task:
        {task}
        """

    else:
        return "Error: Invalid prompting technique."

    return generate_response(prompt)

def compare_prompting_techniques(task):

    techniques = ["zero-shot", "one-shot", "few-shot"]

    results = {}

    for technique in techniques:

        response = test_prompt(task, technique)

        results[technique] = response

    return results