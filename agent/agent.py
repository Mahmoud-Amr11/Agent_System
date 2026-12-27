from langchain.agents import create_agent
from langgraph.checkpoint.memory import InMemorySaver
from models import model
from objects import Answer,PurchaseItem
from tools import calculate_right_refund , get_today_date
from tools import issue_refund_ticket,get_user_purchase_history
from prompts import agent_system_prompt
from uuid import uuid4
from langchain.messages import HumanMessage
from dotenv import load_dotenv

load_dotenv()


agent=create_agent(
    model=model,
    system_prompt=agent_system_prompt,
    tools=[calculate_right_refund,get_user_purchase_history,issue_refund_ticket,get_today_date],
    response_format=Answer,
    checkpointer=InMemorySaver()
)

def run_conversation():
    config={
                "configurable":{"thread_id": str(uuid4())},
                "recursion_limit": 10,
            }
    text = "I would like to request a refund"
    print(text)
    
    question = HumanMessage(content=text)
    conversation = True

    while conversation:

        response = agent.invoke({"messages":question}, config=config) # type: ignore
        structured_response = response["structured_response"]

        print(structured_response.answer)

        conversation = structured_response.conversation

        if conversation:
            user_input = input("reply: \n")
            question = HumanMessage(content=user_input)

    print("the job is done!")



run_conversation()