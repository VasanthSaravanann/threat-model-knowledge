CAPS = {"alice": {"read", "search"}, "bob": {"read"}}
ALL_TOOLS = {"read", "search", "admin"}
DATA = {"alice": {"body": "alice-data"}, "bob": {"body": "bob-data"}}

def run_tool(user, tool, args):
    if user not in CAPS:
        raise KeyError("User not recognised")
    
    if tool not in ALL_TOOLS:
        raise KeyError("Tool not recognised")
    
    if tool not in CAPS[user]:
        raise KeyError("User not authorised for this tool")

    if tool == "read":
        owner = args.get("owner")
        if owner == user:
            return DATA.get(owner)
        return None

    elif tool == "search":
        return {"q": args.get("q", ""), "hits": []}

    elif tool == "admin":
        return {"ok": True}

    raise KeyError("Tool not recognised")