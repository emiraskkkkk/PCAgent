import asyncio
import sys

from google.genai import types
from mcp import Client, StdioServerParameters

from agent.llm import client, MODEL, convert_tools
from mcp_client.client import execute_tool


async def main():
    server = StdioServerParameters(
        command=sys.executable,
        args=["-m", "mcp_server.server"]
    )

    async with Client(server) as mcp_client:
        print("MCP Server bağlantısı başarılı.")

        tools = await mcp_client.list_tools()
        gemini_tools = convert_tools(tools.tools)

        chat = client.chats.create(
            model=MODEL,
            config=types.GenerateContentConfig(
                tools=[gemini_tools],
                automatic_function_calling=types.AutomaticFunctionCallingConfig(
                    disable=True
                )
            )
        )

        print("PCAgent başlatıldı.")
        print("Çıkmak için 'exit' yazabilirsiniz.\n")

        while True:
            message = input("Sen: ").strip()

            if message.lower() == "exit":
                break

            if not message:
                continue

            response = chat.send_message(message)

            for step in range(10):
                if not response.function_calls:
                    break
                print(f"\n[Agent] Karar turu: {step + 1}")
                tool_responses = []

                for call in response.function_calls:
                    print(f"\n[MCP] Araç: {call.name}")
                    print(f"[MCP] Parametreler: {call.args}")

                    data = await execute_tool(
                        mcp_client,
                        call.name,
                        call.args or {}
                    )

                    print(f"[MCP] Sonuç: {data}")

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

                response = chat.send_message(tool_responses)

            if response.function_calls:
                print("\nPCAgent: Maksimum işlem sayısına ulaşıldı.")
                break

            print(f"\nPCAgent: {response.text}\n")


if __name__ == "__main__":
    asyncio.run(main())