from utils.helpers import generate_response


def evaluate_response(task, response):

    if not task.strip():
        return "Error: Task cannot be empty."

    if not response.strip():
        return "Error: Response cannot be empty."

    evaluation_prompt = f"""
    You are an expert AI Response Evaluator.

    Evaluate the following AI response.

    Original Task:
    {task}

    AI Response:
    {response}

    Evaluate these four criteria:

    1. Relevance (score out of 10)
    2. Clarity (score out of 10)
    3. Accuracy (score out of 10)
    4. Instruction Following (score out of 10)

    Provide:
    - Individual scores
    - Short explanation for each score
    - Overall score out of 10
    - Suggestions for improvement

    Return the evaluation in a clear structured format.
    """

    return generate_response(evaluation_prompt)