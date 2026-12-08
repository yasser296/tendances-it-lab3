import asyncio
from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain.agents import create_agent
from langchain_ollama import ChatOllama

client = MultiServerMCPClient({
    "budget": {
        "url": "http://127.0.0.1:3333/mcp",
        "transport": "streamable_http"
    },
    "calculator": {
        "url": "http://127.0.0.1:3334/mcp",
        "transport": "streamable_http"
    },
    "travel_search": {
        "url": "http://127.0.0.1:3335/mcp",
        "transport": "streamable_http"
    },
    "weather": {
        "url": "http://127.0.0.1:3336/mcp",
        "transport": "streamable_http"
    },
    "currency": {
        "url": "http://127.0.0.1:3337/mcp",
        "transport": "streamable_http"
    }
})


async def run_travel_agent(user_request):
    tools = await client.get_tools()

    llm = ChatOllama(
        model="qwen3.5:2b",
        temperature=0,
        reasoning=True
    )

    agent = create_agent(
        model=llm,
        tools=tools,
        system_prompt="""
        You are a travel planning agent.
        Use tools when needed.
        Clearly identify illustrative data and estimates.
        """
    )

    response = await agent.ainvoke({
        "messages": [
            {"role": "user", "content": user_request}
        ]
    })

    return response["messages"]


if __name__ == "__main__":
    query = input("Describe your trip: ")
    messages = asyncio.run(run_travel_agent(query))
    print(messages[-1].content)