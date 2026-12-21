
import os
from pathlib import Path

from dotenv import load_dotenv
from langchain_ollama import ChatOllama
from langchain_core.messages import (
    SystemMessage,
    HumanMessage,
    ToolMessage
)
from langgraph.graph import StateGraph, MessagesState
from langgraph.graph import START, END
from langgraph.prebuilt import ToolNode, tools_condition

from energy_tools import ENERGY_TOOLS
from investigation_tools import INVESTIGATION_TOOLS
from anomaly_tools import detect_anomalies


ROOT_DIR = Path(__file__).resolve().parents[1]
load_dotenv(ROOT_DIR / ".env")


# Register all analytical tools.
TOOLS = [
    *ENERGY_TOOLS,
    detect_anomalies,
    *INVESTIGATION_TOOLS
]


# Initialize the local language model.
llm = ChatOllama(
    model=os.getenv("OLLAMA_MODEL", "qwen3:8b"),
    temperature=0,
    num_ctx=16384,
    reasoning=False
)

llm_with_tools = llm.bind_tools(TOOLS)



SYSTEM_PROMPT = """
You are an AI Manufacturing Energy Analyst specializing
in industrial analytics and continuous improvement.

You have access to 10 analytical tools connected to
historical energy measurements from a steel manufacturing
facility during 2018.

RULES:

- Use analytical tools to support numerical claims.
- Never invent measurements or statistics.
- Use multiple tools when necessary.
- Use conversation history to understand follow-up questions.
- Distinguish energy consumption (kWh) from demand (kW).
- Measurements represent 15-minute intervals.
- Peak demand represents maximum recorded interval-average demand.
- Anomalies are investigation candidates, not confirmed faults.
- Lower energy consumption does not prove improved efficiency.
- Never generalize facility results to the entire steel industry.
- Never invent production volumes, equipment details or tariffs.
- Distinguish verified findings from possible explanations.
- Explain important data limitations.
- Identify the analytical tools supporting your findings.
- Recommend practical actions for human review.
- Never claim that a failed tool returned valid results.

For complex investigations, use these sections:

### Executive Summary
### Key Findings
### Recommended Actions
### Limitations

Avoid repeating the same statistics across sections.
For simple questions, provide a short direct answer.
Keep responses professional and concise.
"""



def analyst_node(state: MessagesState):

    messages = [
        SystemMessage(content=SYSTEM_PROMPT),
        *state["messages"]
    ]

    response = llm_with_tools.invoke(messages)

    return {"messages": [response]}


# Build the LangGraph workflow.
workflow = StateGraph(MessagesState)

workflow.add_node("analyst", analyst_node)
workflow.add_node("tools", ToolNode(TOOLS))

workflow.add_edge(START, "analyst")

workflow.add_conditional_edges(
    "analyst",
    tools_condition,
    {
        "tools": "tools",
        "__end__": END
    }
)

workflow.add_edge("tools", "analyst")

agent = workflow.compile()


def ask_analyst(question):

    print("\n===== AI INVESTIGATION STARTED =====")

    final_answer = ""

    for state in agent.stream(
        {
            "messages": [
                HumanMessage(content=question)
            ]
        },
        config={"recursion_limit": 20},
        stream_mode="values"
    ):

        message = state["messages"][-1]

        if isinstance(message, ToolMessage):

            print(
                f"\n[TOOL COMPLETED] {message.name}"
            )

        elif getattr(message, "tool_calls", None):

            for call in message.tool_calls:

                print(
                    f"\n[AI TOOL CALL] {call['name']}"
                )

                print(
                    f"Arguments: {call['args']}"
                )

        elif message.type == "ai":

            final_answer = message.content

    print("\n===== AI ANALYSIS =====\n")
    print(final_answer)

    return final_answer


if __name__ == "__main__":

    print("=" * 55)
    print("AI MANUFACTURING ENERGY ANALYST")
    print("Powered by Qwen3, LangGraph and PostgreSQL")
    print("=" * 55)

    print("\nAvailable analytical tools:")

    for analytical_tool in TOOLS:
        print(f" - {analytical_tool.name}")

    print("\nType 'exit' to close the analyst.")

    while True:

        question = input("\nAsk the AI analyst: ")

        if question.lower().strip() in [
            "exit", "quit"
        ]:
            break

        if not question.strip():
            continue

        try:
            ask_analyst(question)

        except Exception as error:
            print(f"\nInvestigation error: {error}")
