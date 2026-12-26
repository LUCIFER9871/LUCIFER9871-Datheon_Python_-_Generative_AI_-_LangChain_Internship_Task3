
from langchain_ollama import ChatOllama
from langchain.agents import create_agent
from tools import tools


# 1. Initialize local Qwen model
import os
from dotenv import load_dotenv

load_dotenv()

MODEL_NAME = os.getenv("OLLAMA_MODEL", "qwen2.5:3b")

llm = ChatOllama(
    model=MODEL_NAME,
    temperature=0,
)

# 2. Create AI agent with all available tools
agent = create_agent(
    model=llm,
    tools=tools,
    system_prompt="""
    You are an intelligent autonomous AI assistant.

    You have access to three tools:
    1. web_search: Search the internet.
    2. calculator: Perform mathematical calculations.
    3. read_local_file: Read files from sample_data.

    Instructions:
    - Understand the user's request.
    - Select the appropriate tool automatically.
    - Use multiple tools when necessary.
    - Never invent search results or file contents.
    - If a tool fails, explain the error.
    - Provide a clear final answer.
    """
)


# 3. Run the agent
def run_agent(user_input):

    print("\nUser:", user_input)
    print("\nAgent is thinking...\n")

    try:
        response = agent.invoke(
            {
                "messages": [
                    {"role": "user", "content": user_input}
                ]
            }
        )

        # Display final response
        final_message = response["messages"][-1]

        print("AI Agent:", final_message.content)

    except Exception as e:
        print("Agent Error:", str(e))


# 4. Main application
if __name__ == "__main__":

    print("=" * 50)
    print(" MULTI-TOOL AUTONOMOUS AI AGENT ")
    print("=" * 50)

    print("\nAvailable tools:")
    print("1. Web Search")
    print("2. Calculator")
    print("3. Local File Reader")

    print("\nType 'exit' to quit.")

    while True:

        user_input = input("\nYou: ").strip()

        if user_input.lower() in ["exit", "quit"]:
            print("Agent stopped.")
            break

        if not user_input:
            continue

        run_agent(user_input)
