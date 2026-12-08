import streamlit as st
import asyncio
from agent import run_travel_agent

st.title("Agentic Travel Planner (MCP)")

query = st.text_input("Describe your trip")

if st.button("Plan My Trip"):
    messages = asyncio.run(run_travel_agent(query))

    st.subheader("Tool Calls")

    for message in messages:
        if message.type == "ai":
            for call in message.tool_calls:
                st.write(call["name"])
                st.write(call["args"])

        elif message.type == "tool":
            st.write("Result:", message.content)

    st.subheader("Travel Plan")
    st.write(messages[-1].content)