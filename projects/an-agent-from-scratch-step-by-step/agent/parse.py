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
