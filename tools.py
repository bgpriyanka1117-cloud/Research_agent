from tool.tavily_tool import tavily_search
from tool.calculator_tool import calculator

def run_tool(tool_name, tool_input):
    tool_name = tool_name.strip().lower()

    if "tavily" in tool_name:
        return tavily_search(tool_input)

    elif "calculator" in tool_name:
        return calculator(tool_input)

    else:
        return f"❌ Unknown tool: {tool_name}"