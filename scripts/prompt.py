import boto3
import uuid

client = boto3.client('bedrock-agent-runtime', region_name='us-east-1')

response = client.invoke_agent(
    agentId='YBZUKMLKCR',
    agentAliasId='8SWTTBAWIE',
    sessionId=str(uuid.uuid4()),  # or reuse an existing one
    inputText="please provide data profiling for account investment?"
)

final_answer = ""

for event in response['completion']:
    if 'chunk' in event:
        chunk_bytes = event['chunk']['bytes']
        final_answer += chunk_bytes.decode('utf-8')
    elif 'trace' in event:
        # Optional: print trace info for debugging
        print("Trace:", event['trace'])

print("Agent response:", final_answer)


# aws bedrock-agent invoke-agent \
#                   --agent-id YBZUKMLKCR \
#                   --session-id 098f4b40-864e-479e-b4f8-62ad7b2241ed \
#                   --input-text "What's the weather like in Pune today?" \
#                                --region us-east-1