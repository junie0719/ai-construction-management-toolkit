
import json

import pandas as pd
import plotly.express as px
import streamlit as st

from langchain_core.messages import (
    HumanMessage,
    AIMessage,
    ToolMessage
)

from manufacturing_agent import agent
from energy_tools import (
    get_energy_summary,
    get_monthly_trends
)


st.set_page_config(
    page_title="Industrial Energy Intelligence",
    page_icon="🏭",
    layout="wide"
)


# Session state
if "messages" not in st.session_state:
    st.session_state.messages = []

if "agent_history" not in st.session_state:
    st.session_state.agent_history = []


@st.cache_data
def load_dashboard_data():

    summary = json.loads(
        get_energy_summary.invoke({})
    )[0]

    monthly = pd.DataFrame(
        json.loads(
            get_monthly_trends.invoke({})
        )
    )

    return summary, monthly


def display_message(message):

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

        if message.get("tools"):

            tool_names = list(dict.fromkeys(
                tool["name"]
                for tool in message["tools"]
            ))

            st.caption(
                "Tools executed: " +
                ", ".join(tool_names)
            )

            with st.expander("Supporting tool evidence"):

                for tool_result in message["tools"]:

                    st.write(
                        f"**{tool_result['name']}**"
                    )

                    st.code(
                        tool_result["content"],
                        language="json"
                    )


# Sidebar
with st.sidebar:

    st.title("🏭 Industrial AI")

    st.caption("Manufacturing Energy Intelligence")

    st.divider()

    st.subheader("System Architecture")

    st.write("**LLM:** Qwen3 8B")
    st.write("**Orchestration:** LangGraph")
    st.write("**Database:** PostgreSQL")
    st.write("**ML:** Isolation Forest")
    st.write("**Analytical Tools:** 10")
    st.write("**Dataset:** Steel Industry, 2018")
    st.write("**Database Access:** Read-only role")

    st.divider()

    if st.button(
        "Clear conversation",
        use_container_width=True
    ):

        st.session_state.messages = []
        st.session_state.agent_history = []
        st.rerun()

    reports = [
        message["content"]
        for message in st.session_state.messages
        if message["role"] == "assistant"
    ]

    if reports:

        report = (
            "# Industrial Energy Intelligence\n\n"
            "## AI Investigation Report\n\n"
            + "\n\n---\n\n".join(reports)
        )

        st.download_button(
            label="Download investigation report",
            data=report,
            file_name="manufacturing_report.md",
            mime="text/markdown",
            use_container_width=True
        )

    st.divider()

    st.caption(
        "AI-assisted decision support. "
        "Findings require human review."
    )


# Main heading
st.title("Industrial Energy Intelligence")

st.caption(
    "AI-powered manufacturing analytics "
    "and continuous improvement"
)


dashboard_tab, analyst_tab = st.tabs([
    "Performance Dashboard",
    "AI Manufacturing Analyst"
])


# Dashboard
with dashboard_tab:

    try:

        summary, monthly = load_dashboard_data()

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Total Energy",
            f"{float(summary['total_energy_kwh']):,.2f} kWh"
        )

        col2.metric(
            "Peak Demand",
            f"{float(summary['peak_demand_kw']):,.2f} kW"
        )

        col3.metric(
            "Historical Measurements",
            "35,040"
        )

        st.caption(
            "Historical reporting period: "
            "January–December 2018"
        )

        monthly["total_energy_kwh"] = pd.to_numeric(
            monthly["total_energy_kwh"]
        )

        month_column = (
            "month_name"
            if "month_name" in monthly.columns
            else "month"
        )

        fig = px.bar(
            monthly,
            x=month_column,
            y="total_energy_kwh",
            title="Monthly Energy Consumption",
            labels={
                month_column: "Month",
                "total_energy_kwh": "Energy (kWh)"
            }
        )

        fig.update_layout(
            height=450,
            margin=dict(l=20, r=20, t=60, b=20)
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        with st.expander("View monthly data"):

            st.dataframe(
                monthly,
                use_container_width=True,
                hide_index=True
            )

    except Exception as error:

        st.warning(
            f"Dashboard could not be loaded: {error}"
        )


# AI Analyst
with analyst_tab:

    st.subheader("AI Manufacturing Analyst")

    st.caption(
        "Investigate historical energy performance "
        "using SQL analytics and machine learning."
    )

    with st.expander("Example investigation questions"):

        st.markdown("""
        - Compare January and February 2018.
        - Investigate unusual overnight consumption.
        - Which month had the highest energy consumption?
        - Compare weekday and weekend performance.
        - Estimate January energy costs at 0.12 per kWh.
        """)

    for message in st.session_state.messages:

        display_message(message)

    question = st.chat_input(
        "Ask the AI manufacturing analyst..."
    )

    if question:

        user_message = {
            "role": "user",
            "content": question
        }

        st.session_state.messages.append(
            user_message
        )

        display_message(user_message)

        try:

            with st.spinner(
                "AI analyst is investigating..."
            ):

                history = [
                    *st.session_state.agent_history,
                    HumanMessage(content=question)
                ]

                result = agent.invoke(
                    {"messages": history},
                    config={"recursion_limit": 20}
                )

                new_messages = result["messages"][
                    len(history):
                ]

                final_answer = ""
                tool_results = []

                for message in new_messages:

                    if isinstance(message, ToolMessage):

                        tool_results.append({
                            "name": message.name,
                            "content": message.content
                        })

                    elif isinstance(message, AIMessage):

                        if not message.tool_calls:

                            final_answer = message.content

                if not final_answer:

                    raise RuntimeError(
                        "No final analysis was generated."
                    )

                st.session_state.agent_history = (
                    result["messages"]
                )

                assistant_message = {
                    "role": "assistant",
                    "content": final_answer,
                    "tools": tool_results
                }

                st.session_state.messages.append(
                    assistant_message
                )

            st.rerun()

        except Exception as error:

            st.error(
                f"Investigation failed: {error}"
            )
