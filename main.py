from dotenv import load_dotenv

load_dotenv()

from langchain.agents import create_agent
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI
from langchain_tavily import TavilySearch


# LLM
llm = ChatOpenAI(model="gpt-5")


# Tools
tools = [TavilySearch()]


# Agent
agent = create_agent(
    model=llm,
    tools=tools,
)


# Main
def main():

    print("Hello from langchain-course!")

    result = agent.invoke(
        {
            "messages": HumanMessage(
                content="""
                search for 3 job postings for an ai engineer
                using langchain in the bay area on linkedin
                and list their details
                """
            )
        }
    )

    print(result)


if __name__ == "__main__":
    main()