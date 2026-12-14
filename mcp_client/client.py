import asyncio
import sys
import json
import os

from mcp import Client, StdioServerParameters


async def execute_tool(client, tool_name, arguments):
    result = await client.call_tool(tool_name, arguments)

    if result.is_error:
        if result.content:
            return {"error": result.content[0].text}

        return {"error": "Araç çalıştırılırken hata oluştu."}

    if result.structured_content is not None:
        return result.structured_content

    if not result.content:
        return {"error": "Araç boş sonuç döndürdü."}

    try:
        data = []

        for item in result.content:
            data.append(json.loads(item.text))

        if len(data) == 1:
            return data[0]

        return data

    except (json.JSONDecodeError, AttributeError):
        return {"error": "Araç sonucu okunamadı."}


async def main():
    server = StdioServerParameters(
        command=sys.executable,
        args=["-m", "mcp_server.server"]
    )

    async with Client(server) as client:
        print("MCP Server bağlantısı başarılı.")

        tools = await client.list_tools()

        print("\nMevcut araçlar:")

        for tool in tools.tools:
            print(f"Araç adı: {tool.name}")

        path = os.path.expanduser("~/Downloads")

        tests = [
            ("get_cpu_usage", {}),
            ("get_ram_usage", {}),
            ("get_disk_usage", {}),
            ("get_top_cpu_processes", {"limit": 5}),
            ("get_top_ram_processes", {"limit": 5}),
            ("find_large_files", {"path": path, "limit": 5}),
            ("find_large_folders", {"path": path, "limit": 5}),
            ("get_system_info", {})
        ]

        for tool_name, arguments in tests:
            print(f"\n=== {tool_name} ===")

            data = await execute_tool(client, tool_name, arguments)

            print(json.dumps(data, indent=4, ensure_ascii=False))


if __name__ == "__main__":
    asyncio.run(main())