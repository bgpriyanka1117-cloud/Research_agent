from planner import create_plan
from executor import execute_agent
from memory import Memory


def main():
    query = input("Enter your query: ")

    print("\nPlanning Phase...")
    plan = create_plan(query)
    print("Plan:", plan)

    # Initialize memory
    memory = Memory()
    memory.add("Plan:\n" + plan)

    print("\nExecution Phase...")
    execute_agent(query, memory)


if __name__ == "__main__":
    main()