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
