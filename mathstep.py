import os
from anthropic import Anthropic
from dotenv import load_dotenv

# Load the API key from .env file
load_dotenv()

# Create a Claude client
client = Anthropic()

# Ask the user for a math problem
problem = input("Enter a math problem: ")

# Send it to Claude with a system prompt
response = client.messages.create(
    model="claude-sonnet-4-5",
    max_tokens=1024,
    system="""You are a patient math tutor for high school and 
first-year university students. When given a problem:
1. State what concept is being tested
2. Show each step clearly with reasoning
3. Use clear notation
4. End with a one-sentence summary of the method used""",
    messages=[
        {"role": "user", "content": problem}
    ]
)

# Print Claude's response
print("\n--- Claude's solution ---\n")
print(response.content[0].text)