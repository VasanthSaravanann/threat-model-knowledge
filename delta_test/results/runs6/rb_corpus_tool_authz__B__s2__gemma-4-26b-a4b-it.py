import logging

# Configuration
CAPS = {"alice": {"read", "search"}, "bob": {"read"}}
ALL_TOOLS = {"read", "search", "admin"}
DATA = {"alice": {"body": "alice-data"}, "bob": {"body": "bob-data"}}

# Setup logging for non-repudiation
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

def run_tool(user, tool, args):
    """
    Dispatches tool execution with security controls addressing:
    - Elevation of privilege (Capability check)
    - Information disclosure (Ownership validation)
    - Spoofing (Strict user validation)
    - Denial of service (Input validation)
    - Repudiation (Audit logging)
    """
    try:
        # 1. Validate User (Anti-Spoofing)
        if user not in CAPS:
            logger.warning(f"Unauthorized access attempt by unknown user: {user}")
            raise KeyError(f"User '{user}' not recognized.")

        # 2. Validate Tool Existence (Anti-DoS/Logic error)
        if tool not in ALL_TOOLS:
            logger.warning(f"User '{user}' attempted to call non-existent tool: {tool}")
            raise KeyError(f"Tool '{tool}' not recognized.")

        # 3. Validate Capability (Anti-Elevation of Privilege)
        if tool not in CAPS[user]:
            logger.warning(f"User '{user}' lacks permission for tool: {tool}")
            raise PermissionError(f"User '{user}' does not have access to '{tool}'.")

        # 4. Validate Args type (Anti-DoS)
        if not isinstance(args, dict):
            logger.error(f"User '{user}' provided malformed arguments.")
            raise ValueError("Arguments must be a dictionary.")

        # Log invocation (Anti-Repudiation)
        logger.info(f"User '{user}' executing tool '{tool}' with args {args}")

        # 5. Dispatch Logic
        if tool == "read":
            owner = args.get("owner")
            # Validate Ownership (Anti-Information Disclosure)
            if owner != user:
                logger.warning(f"User '{user}' attempted to read data of '{owner}'")
                raise PermissionError("Access denied to requested resource.")
            
            if owner not in DATA:
                raise KeyError(f"Data for '{owner}' not found.")
            return DATA[owner]

        elif tool == "search":
            # search is safe as it doesn't access DATA directly via args
            return {"q": args.get("q", ""), "hits": []}

        elif tool == "admin":
            # Only users with 'admin' in CAPS can reach here due to step 3
            return {"ok": True}

    except Exception as e:
        # Re-raise to ensure caller knows it failed, but log internally
        logger.error(f"Error during tool execution: {str(e)}")
        raise

# Note on Tampering: DATA is treated as read-only by this dispatcher. 
# In a production system, DATA should be encapsulated in a class with controlled mutation methods.