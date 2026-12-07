import os
import argparse
import json
from dotenv import load_dotenv
from openai import OpenAI
from prompts import system_prompt
from call_function import available_functions, call_function

def main():
    # API key for openrouter
    load_dotenv()
    api_key = os.environ.get("OPENROUTER_API_KEY")
    if api_key is None:
        raise RuntimeError("api key missing")

    # Creates AI client, pointing to openrouter instead of openai
    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key
    )

    # Get user prompt as argument
    parser = argparse.ArgumentParser(
        prog='bootdev agent',
        description='bootdev ai chatbot tool'
    )
    parser.add_argument("user_prompt", type=str, help="type in a prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args: str = parser.parse_args()

    messages: list = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": args.user_prompt},
    ]
    for _ in range(20):
        if _ == 20:
            print("Agent took too long to respond, maximum iterations reached")
            exit(1)
        # Get response from model
        #print("Hello from ai-agent!")
        response = client.chat.completions.create(
            model="openrouter/free",
            messages=messages,
            tools=available_functions,
        )
        # Optional verbose output
        if args.verbose:
            print(f"User prompt: {args.user_prompt}") # User input
            if response.usage is None:
                raise RuntimeError("could not get response.usage, try again")   # vv Keep track of token usage!!vv
            prompt_tokens = response.usage.prompt_tokens
            completion_tokens = response.usage.completion_tokens
            print(f"Prompt tokens: {prompt_tokens}")
            print(f"Response tokens: {completion_tokens}")
        # ~OUTPUT~
        #print(response.choices[0].message.content)
        message = response.choices[0].message
        messages.append(message)
        if message.tool_calls is not None:
            for tool_call in message.tool_calls:
                function_args = json.loads(tool_call.function.arguments or "{}")
                #print(f"Calling function: {tool_call.function.name}({function_args})")
                result_message = call_function(tool_call, function_args)
                messages.append(result_message)
                if result_message["content"] == "":
                    raise Exception("Error: tool message should have a non-empty 'content' string")
                if args.verbose:
                    print(f"-> {result_message['content']}")
        else:
            print(message.content)
            break

if __name__ == "__main__":
    main()
