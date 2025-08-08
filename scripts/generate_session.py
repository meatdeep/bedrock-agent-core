import uuid
import boto3

client = boto3.client('bedrock-agent-runtime')

response = client.invoke_agent(
    agentId='YBZUKMLKCR',
    agentAliasId='8SWTTBAWIE',
    sessionId=str(uuid.uuid4()),  # or reuse an existing one
    inputText='Hello, what can you do?',
)

session_id = str(uuid.uuid4())
print(session_id)
