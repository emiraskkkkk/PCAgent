import asyncio
import sys
import httpx2

from google.genai import types, errors
from mcp import Client, StdioServerParameters

from agent.llm import client, MODEL, convert_tools
from agent.prompts import SYSTEM_PROMPT
from mcp_client.client import execute_tool
from interfaces.terminal import (
    show_header,
    show_step,
    show_tool,
    show_result,
    show_answer
)


def send_message(chat, message):
    try:
        return chat.send_message(message)

    except httpx2.RequestError:
        print("PCAgent: Bağlantı hatası. İnternet bağlantınızı kontrol edin.")
        return None

    except errors.APIError as error:
        if error.code == 503:
            print("PCAgent: Sunucu yoğun. Lütfen tekrar deneyin.")

        elif error.code == 429:
            print("PCAgent: API kullanım sınırına ulaşıldı.")

        elif error.code in (401, 403):
            print("PCAgent: API erişim hatası.")

        else:
            print(f"PCAgent: API hatası oluştu. Kod: {error.code}")

        return None


def create_chat(gemini_tools):
    return client.chats.create(
        model=MODEL,
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_PROMPT,
            tools=[gemini_tools],
            automatic_function_calling=types.AutomaticFunctionCallingConfig(
                disable=True
            )
        )
    )


async def main():
    server = StdioServerParameters(
        command=sys.executable,
        args=["-m", "mcp_server.server"]
    )

    async with Client(server) as mcp_client:
        tools = await mcp_client.list_tools()
        gemini_tools = convert_tools(tools.tools)

        chat = create_chat(gemini_tools)

        show_header(len(tools.tools))

        while True:
            message = input("Sen: ").strip()

            if message.lower() == "exit":
                break

            if not message:
                continue

            response = send_message(chat, message)

            if response is None:
                continue

            for step in range(10):
                if not response.function_calls:
                    break

                show_step(step + 1)

                tool_responses = []

                for call in response.function_calls:
                    arguments = call.args or {}

                    show_tool(call.name, arguments)

                    data = await execute_tool(
                        mcp_client,
                        call.name,
                        arguments
                    )

                    show_result(data)

                    if call.name in ("find_large_files", "find_large_folders"):
                        for key in ("files", "folders"):
                            if key in data:
                                data[key] = [
                                    {
                                        "id": i,
                                        "size_mib": item["size_mib"]
                                    }
                                    for i, item in enumerate(data[key], 1)
                                ]

                    tool_response = types.Part(
                        function_response=types.FunctionResponse(
                            id=call.id,
                            name=call.name,
                            response=data
                        )
                    )

                    tool_responses.append(tool_response)

                response = send_message(chat, tool_responses)

                if response is None:
                    break

            if response is None:
                chat = create_chat(gemini_tools)
                continue

            if response.function_calls:
                print("\nPCAgent: Maksimum işlem sayısına ulaşıldı.")
                chat = create_chat(gemini_tools)
                continue

            show_answer(response.text or "Yanıt alınamadı.")


if __name__ == "__main__":
    asyncio.run(main())