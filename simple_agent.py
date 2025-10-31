def get_weather(location: str) -> dict:
    # In a real app this might call a weather API.
    fake_data = {
        "New York": {"temp": 63, "conditions": "clear"},
        "Seattle": {"temp": 58, "conditions": "rain"},
    }
    result = fake_data.get(location, {"temp": 70, "conditions": "unknown"})
    return {"location": location, **result}


from typing import Any

weather_tool: Any = {
    "type": "function",
    "function": {
        "name": "get_weather",
        "description": "Get current weather for a given city.",
        "parameters": {
            "type": "object",
            "properties": {"location": {"type": "string", "description": "City name"}},
            "required": ["location"],
        },
    },
}


from openai import OpenAI

client = OpenAI()

response = client.chat.completions.create(
    model="gpt-5-nano",  # or gpt-4o
    messages=[
        {"role": "system", "content": "You are a helpful weather assistant."},
        {"role": "user", "content": "What's the weather in Seattle?"},
    ],
    tools=[weather_tool],  # <-- expose your tool
)


# Get the model's first message and tool call
message = response.choices[0].message
tool_call = message.tool_calls[0]  # type: ignore

# Execute the tool
import json

args = json.loads(tool_call.function.arguments)  # type: ignore
tool_result = get_weather(**args)

# Build the message list for the follow-up call
messages = [
    {"role": "system", "content": "You are a helpful weather assistant."},
    {"role": "user", "content": "What's the weather in Seattle?"},
    message,  # The assistant's tool call message
    {
        "role": "tool",
        "tool_call_id": tool_call.id,
        "content": str(tool_result),
    },
]

# Send the final round
final = client.chat.completions.create(
    model="gpt-4o",
    messages=messages,
)

print(final.choices[0].message.content)
