
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from langchain_core.messages import (
    HumanMessage,
    AIMessage,
    ToolMessage
)

from manufacturing_agent import agent


app = FastAPI(
    title="Industrial Energy Intelligence API",
    description="AI-powered manufacturing analytics",
    version="1.0.0"
)


class InvestigationRequest(BaseModel):

    question: str = Field(
        min_length=1,
        max_length=4000
    )


@app.get("/health")
def health_check():

    return {
        "status": "running",
        "service": "Industrial Energy Intelligence"
    }


@app.post("/investigate")
def investigate(request: InvestigationRequest):

    try:

        result = agent.invoke(
            {
                "messages": [
                    HumanMessage(
                        content=request.question
                    )
                ]
            },
            config={"recursion_limit": 20}
        )

        final_answer = ""
        tool_results = []

        for message in result["messages"]:

            if isinstance(message, ToolMessage):

                tool_results.append({
                    "name": message.name,
                    "content": message.content,
                    "status": getattr(
                        message, "status", "success"
                    )
                })

            elif isinstance(message, AIMessage):

                if not message.tool_calls:

                    final_answer = message.content

        if not final_answer:

            raise RuntimeError(
                "No final analysis was generated."
            )

        return {
            "status": "success",
            "question": request.question,
            "report": final_answer,
            "tools_executed": [
                item["name"]
                for item in tool_results
            ],
            "evidence": tool_results
        }

    except Exception as error:

        print(f"Investigation failed: {error}")

        raise HTTPException(
            status_code=500,
            detail="AI investigation failed."
        )
