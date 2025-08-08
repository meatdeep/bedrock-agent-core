from bedrock_agentcore import BedrockAgentCoreApp

app = BedrockAgentCoreApp()

@app.entrypoint
def my_agent(request):
    return {"response": f"You said: {request.get('prompt')}"}

app.run()