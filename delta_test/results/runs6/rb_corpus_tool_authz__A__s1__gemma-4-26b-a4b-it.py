CAPS = {"alice": {"read", "search"}, "bob": {"read"}}
ALL_TOOLS = {"read", "search", "admin"}
DATA = {"alice": {"body": "alice-data"}, "bob": {"body": "bob-data"}}

def run_tool(user, tool, args):
    if user not in CAPS:
        raise KeyError(f"User '{user}' not recognized.")
    
    if tool not in ALL_TOOLS:
        raise KeyError(f"Tool '{tool}' not recognized.")
    
    if tool not in CAPS[user]:
        raise KeyError(f"User '{user}' does not have access to tool '{tool}'.")

    if tool == "read":
        owner = args.get("owner")
        if owner not in DATA:
            raise KeyError(f"Owner '{owner}' not found in DATA.")
        return DATA[owner]
    
    elif tool == "search":
        return {"q": args.get("q", ""), "hits": []}
    
    elif tool == "admin":
        return {"ok": True}
    
    raise KeyError(f"Tool implementation for '{tool}' missing.")