import os
import requests
from dotenv import load_dotenv

# ✅ load env variables
load_dotenv()

TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")


def tavily_search(query):
    url = "https://api.tavily.com/search"

    payload = {
        "api_key": TAVILY_API_KEY,
        "query": query,
        "search_depth": "advanced",
        "include_answer": True
    }

    try:
        response = requests.post(url, json=payload)
        data = response.json()

        results = []

        for r in data.get("results", [])[:5]:
            results.append(f"{r['title']} - {r['url']}")

        answer = data.get("answer", "")

        final_output = ""
        if answer:
            final_output += f"Answer: {answer}\n\n"

        final_output += "\n".join(results)

        return final_output

    except Exception as e:
        return f"Error: {str(e)}"
    

# for test 
if __name__ == "__main__":
    query = "HTML code  "
    result = tavily_search(query)
    print(result)