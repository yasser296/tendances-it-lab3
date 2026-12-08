import streamlit as st
import asyncio
from agent import run_travel_agent
from agent import plan_with_budget, critic_agent

st.title("Agentic Travel Planner (MCP)")

query = st.text_input("Describe your trip")
days = st.number_input("Number of days", min_value=1, value=5)

max_budget = st.number_input(
    "Maximum budget (USD)",
    min_value=0,
    value=500
)

if st.button("Plan My Trip"):
    try:
        with st.spinner("Agent is processing..."):
            messages = asyncio.run(
                plan_with_budget(query, days, max_budget)
            )

            if messages is None:
                st.warning("Insufficient budget.")
                st.stop()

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

        st.subheader("Critic Evaluation")

        evaluation = asyncio.run(
            critic_agent(query, messages[-1].content)
        )

        st.write(evaluation)

    except Exception as e:
        st.exception(e)