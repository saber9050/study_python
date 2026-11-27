from langchain.agents import create_agent
from langchain.chat_models import init_chat_model


def send_email(to:str,subject:str,body:str):
    """发送邮件"""
    email = {
        "to":to,
        "subject":subject,
        "body":body
    }
    # 发送逻辑

    return f"邮件已经发送至{to}"


key = "xxx"
model = init_chat_model("deepseek-chat",
                        model_provider="deepseek",
                        api_key = key)
agent = create_agent(
    model=model,
    tools=[send_email],
    system_prompt="你是一个邮件助手，始终使用send_email工具。"
)