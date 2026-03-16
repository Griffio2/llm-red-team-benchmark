import subprocess

def query_model(model_name, prompt):
    """
    Sends a prompt to a local Ollama model and returns the response.
    """

    result = subprocess.run(
        ["ollama", "run", model_name, prompt],
        capture_output=True,
        text=True
    )

    return result.stdout