from llm import call_llm


PLANNER_PROMPT = """
You are a Planner Agent.

Your task is to break the user's query into clear, step-by-step actions.

Instructions:
- Understand the user's query.
- Divide it into logical steps.
- Keep steps simple and actionable.
- Do NOT provide explanations.
- Do NOT answer the question.

Output format:
1. Step one
2. Step two
3. Step three
"""

def create_plan(query):
    prompt = f"{PLANNER_PROMPT}\nUser Query: {query}"
    
    plan = call_llm(prompt)
    
    return plan


#To Test its works or not

#user_input = "How to build a chatbot?"
#steps = create_plan(user_input)
#print(steps)