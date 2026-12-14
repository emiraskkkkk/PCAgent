import json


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