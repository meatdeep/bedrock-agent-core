# my_agent.py

from bedrock_agentcore import BedrockAgentCoreApp

# Initialize the agent app
app = BedrockAgentCoreApp()

# Define the entrypoint function
@app.entrypoint
def my_agent(request):
    # Extract the prompt from the request
    prompt = request.get("prompt", "No prompt provided")

    # Return a simple response
    return {
        "response": f"Hello! You said: '{prompt}'"
    }

# Run the agent locally (for testing)
if __name__ == "__main__":
    app.run()