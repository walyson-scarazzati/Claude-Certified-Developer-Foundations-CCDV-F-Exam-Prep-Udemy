from dotenv import load_dotenv
load_dotenv()  # Load environment variables from .env file

from langchain_anthropic import ChatAnthropic
from pydantic import BaseModel, Field
from typing import List, Annotated
from operator import add
from langgraph.graph import StateGraph, START, END
from langchain.messages import HumanMessage


llm = ChatAnthropic(model="claude-haiku-4-5")


class GraphSchema(BaseModel):

    messages : Annotated[List,add] = Field(..., description="A list of messages to be processed by the graph.")
    final_answer : str = Field(..., description="The final answer after processing the messages through the graph.")


async def llm_enrich(state:GraphSchema) -> GraphSchema:

    messages = state.messages[-1].content

    prompt = f"""Please remove any grammatical errors and rewrite the following text in a more professional tone:\n\n{messages}"""

    response = await llm.ainvoke(prompt)

    state.messages = state.messages + [response]

    return state 

async def llm_execute(state:GraphSchema)-> GraphSchema:

    enr_message = state.messages[-1].content

    prompt = f"""Answer to this question {enr_message}"""

    response = await llm.ainvoke(prompt)

    state.messages = state.messages + [response]

    return state

async def llm_summarize(state:GraphSchema)-> GraphSchema:

    entire_chat = "\n".join([msg.content for msg in state.messages])

    prompt = f"""Please summarize the following conversation in a concise manner:\n\n{entire_chat}"""

    response = await llm.ainvoke(prompt)

    state.messages = state.messages + [response]
    state.final_answer = response.content

    return state


llm_graph = StateGraph(GraphSchema)

llm_graph.add_node("llm_enrich", llm_enrich)
llm_graph.add_node("llm_execute", llm_execute)
llm_graph.add_node("llm_summarize", llm_summarize)

llm_graph.add_edge(START, "llm_enrich")
llm_graph.add_edge("llm_enrich", "llm_execute")
llm_graph.add_edge("llm_execute", "llm_summarize")
llm_graph.add_edge("llm_summarize", END)

compiled_graph = llm_graph.compile()

# Optional Code
# from IPython.display import display, Image

# img = Image(compiled_graph.get_graph().draw_mermaid_png())
# with open("llm_graph.png", "wb") as f:
#     f.write(img.data)


async def main():
    response = await compiled_graph.ainvoke(
        {
            "messages":[HumanMessage(content="What is the kapital of france?")],
            "final_answer":""
        }
    )
    print(response['final_answer'])

import asyncio
asyncio.run(main())