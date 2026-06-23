import os
import argparse
from dotenv import load_dotenv
from google.genai import types, Client
from google import genai
from call_function import available_functions, call_function

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")


system_prompt = """
You are a helpful AI coding agent.

When a user asks a question or makes a request, make a function call plan. You can perform the following operations:

- List files and directories
- Read file contents
- Execute Python files with optional arguments
- Write or overwrite files

All paths you provide should be relative to the working directory. You do not need to specify the working directory in your function calls as it is automatically injected for security reasons.
"""


def generate_content(client: Client, messages: list[types.Content]):
    return client.models.generate_content(
        model="gemini-2.5-flash",
        contents=messages,
        config=types.GenerateContentConfig(
            temperature=0,
            tools=[available_functions],
            system_instruction=system_prompt,
        ),
    )


def main():
    if not api_key:
        raise RuntimeError("Gemini API key not found!")

    client = genai.Client(api_key=api_key)

    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User Prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    prompt = args.user_prompt

    messages: list[types.Content] = [
        types.Content(role="user", parts=[types.Part(text=prompt)])
    ]

    for _ in range(20):
        res = generate_content(client, messages)

        if res.candidates and len(res.candidates) > 0:
            messages.append(res.candidates[0].content)

        if not res or not res.usage_metadata:
            raise RuntimeError("Request failed!")

        if args.verbose:
            print(f"User prompt: {prompt}")
            print(f"Prompt tokens: {res.usage_metadata.prompt_token_count}")
            print(f"Response tokens: {res.usage_metadata.candidates_token_count}")

        if res.function_calls != None and type(res.function_calls) == list:
            function_results: list[types.Part] = []

            for function_call in res.function_calls:
                function_call_result = call_function(
                    function_call=function_call, verbose=args.verbose
                )

                if (
                    not function_call_result.parts
                    or len(function_call_result.parts) == 0
                ):
                    raise RuntimeError()

                if not function_call_result.parts[0].function_response:
                    raise RuntimeError()

                if not function_call_result.parts[0].function_response.response:
                    raise RuntimeError()

                if args.verbose:
                    print(
                        f"-> {function_call_result.parts[0].function_response.response}"
                    )

                function_results.append(function_call_result.parts[0])

            messages.append(types.Content(role="user", parts=function_results))
        else:
            print(f"Response: {res.text}")
            exit(0)

    print("Max conversation iteration reached!")
    exit(1)


if __name__ == "__main__":
    main()
