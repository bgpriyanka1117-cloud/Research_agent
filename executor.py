from llm import call_llm
from tool.calculator_tool import calculator
from tool.tavily_tool import tavily_search

SYSTEM_PROMPT = """
You are an AI agent.

You MUST follow this format strictly:

Thought: what you think
Action: tool_name[input]
Observation: result
...
Final Answer: your answer

Available tools:
- tavily_search[query]
- calculator[expression]

IMPORTANT:
- Always use Action when needed
- Always end with Final Answer:
"""

def execute_agent(query, memory):
    for step in range(5):
        prompt = SYSTEM_PROMPT + "\n\n"
        prompt += memory.get_context()
        prompt += f"\nUSER: {query}\n"

        response = call_llm(prompt)
        print("\nAgent:\n", response)

        memory.add(response)

        # 🔍 Check if action is present
        if "Action:" in response:
            try:
                action_line = response.split("Action:")[1].strip()

                # Extract tool and input
                tool_name = action_line.split("[")[0]
                tool_input = action_line.split("[")[1].rstrip("]")

                # 🛠 Tool execution
                if "tavily" in tool_name:
                    result = tavily_search(tool_input)

                elif "calculator" in tool_name:
                    result = calculator(tool_input)

                else:
                    result = "Unknown tool"

                print("Observation:", result)

                memory.add(f"Observation: {result}")

            except Exception as e:
                print("Error parsing action:", e)
                break

        # 🛑 Stop condition
        if "Final Answer:" in response:
            print("\n✅ Done")
            break