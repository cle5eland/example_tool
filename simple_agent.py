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

prompt_messages = [
    {"role": "system", "content": "You are a helpful weather assistant."},
    {"role": "user", "content": "What's the weather in Seattle?"},
]

response = client.chat.completions.create(
    model="gpt-5-nano",  # or gpt-4o
    messages=prompt_messages,
    tools=[weather_tool],
)


assistant_message = response.choices[0].message  # type: ignore
if not assistant_message.tool_calls:
    raise RuntimeError("Assistant response did not include any tool calls.")
tool_call = assistant_message.tool_calls[0]  # type: ignore
print(tool_call)


import json

args = json.loads(tool_call.function.arguments)  # type: ignore
tool_result = get_weather(**args)
print("TOOL RESULT:", tool_result)

assistant_message_payload = {
    "role": assistant_message.role,
    "content": assistant_message.content,
}
if assistant_message.tool_calls:
    assistant_message_payload["tool_calls"] = [
        {
            "id": tc.id,
            "type": tc.type,
            "function": {
                "name": tc.function.name,
                "arguments": tc.function.arguments,
            },
        }
        for tc in assistant_message.tool_calls
    ]

final = client.chat.completions.create(
    model="gpt-5-nano",  # or gpt-4o
    messages=[
        *prompt_messages,
        assistant_message_payload,
        {
            "role": "tool",
            "tool_call_id": tool_call.id,
            "content": str(tool_result),
        },
    ],
)
print(final.choices[0].message.content)
