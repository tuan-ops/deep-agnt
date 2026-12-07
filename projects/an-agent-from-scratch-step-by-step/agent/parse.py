def text_blocks(response):
    if not response:
        return []
    res = []
    for k, v in response.items():
        if isinstance(v, list):
            for i in range(len(v)):
                if "text" in v[i].keys():
                    res.append(v[i]["text"])
    return res


def text_of(response):
    res = text_blocks(response)
    if len(res) == 0:
        return ''
    return "\n".join(t.strip() for t in res)


def tool_uses(response):
    return [block for block in response.get("content", []) if block["type"] == "tool_use"]


def wants_tool(response):
    if response.get("stop_reason") == "tool_use":
        return True
    return False


def assistant_message(response):
    res = {'role': 'assistant', 'content': response.get('content',[]) }
    return res
