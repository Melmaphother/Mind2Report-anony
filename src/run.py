# from llms.llm import llm
#
# print("=== Non-streaming Response ===")
# non_stream_response = llm("planner", "Hello! What's your name?", stream=False)
# print(non_stream_response)
#
# print("\n=== Streaming Response ===")
# for chunk in llm("planner", "Could you tell me a short joke?", stream=True):
#     print(chunk, end="", flush=True)
# print()
import asyncio
from typing import List, Union
from langgraph.types import Command

from src.agent.agent import build_agent
from langchain.messages import HumanMessage, AIMessage
from src.utils.logger_config import init_logger, close_logger, get_session_timestamp

graph = build_agent()


class PrintColor:
    BLACK = '\033[30m'
    RED = '\033[31m'
    GREEN = '\033[32m'
    YELLOW = '\033[33m'
    BLUE = '\033[34m'
    PURPLE = '\033[35m'
    CYAN = '\033[36m'
    WHITE = '\033[37m'

    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'
    RESET = '\033[0m'


async def call_agent(
        messages: List[Union[HumanMessage, AIMessage]],
        max_depth: int = 3,
        save_as_html: bool = True,
        save_logs: bool = True
) -> List[Union[HumanMessage, AIMessage]]:
    """
    Call the DeepResearch agent with given messages.

    Args:
        messages: List of conversation messages.
        max_depth: Maximum depth for deep research.
        save_as_html: Whether to save report as HTML.
        save_logs: Whether to save logs to file.

    Returns:
        List[Union[HumanMessage, AIMessage]]: Updated message list with agent response.

    Raises:
        ValueError: If messages list is empty.
    """
    if not messages:
        raise ValueError("Input could not be empty")

    # Initialize logger if save_logs is enabled
    if save_logs:
        init_logger(log_dir="./example/logs")

    state = {
        "messages": messages
    }
    config = {
        "configurable": {
            "depth": max_depth,
            "save_as_html": save_as_html,
            "save_path": "./example/report",
            "log_dir": "./example/logs",
            "session_timestamp": get_session_timestamp()
        }
    }
    output = ""
    try:
        for message in graph.stream(
            input=state, config=config, stream_mode="values"
        ):
            if isinstance(message, Command):
                message = message.update
            if isinstance(message, dict) and "messages" in message:
                if "output" in message and isinstance(message["output"], dict):
                    if "message" in message["output"]:
                        output = message["output"]["message"]
    finally:
        # Close logger after processing
        if save_logs:
            close_logger()

    messages.append(AIMessage(content=output))
    return messages


async def interactive_agent(
        max_depth: int = 3,
        save_as_html: bool = True,
        save_logs: bool = True
):
    """
    Interactive function for conversing with the agent.

    Args:
        max_depth: Maximum depth for deep research.
        save_as_html: Save report as HTML locally.
        save_logs: Save logs to file.
    """
    messages: List[Union[HumanMessage, AIMessage]] = []

    welcome = "Welcome to Mind2Report Deep Research!\n"
    input_prompt = "\nEnter your message and press Enter to send. \nType 'quit' to exit. \nType 'clear' to start a new session.\nPlease enter: "

    print(welcome)
    while True:
        try:
            user_input = input(input_prompt)
        except KeyboardInterrupt:
            print("\nProgram interrupted")
            break

        if user_input.lower() == 'quit':
            print("Exiting conversation, goodbye!")
            break
        if user_input.lower() == 'clear':
            messages = []
            print(welcome)
            continue

        messages.append(HumanMessage(content=user_input))

        print("🚀 Agent is processing...")
        messages = await call_agent(
            messages=messages,
            max_depth=max_depth,
            save_as_html=save_as_html,
            save_logs=save_logs
        )


if __name__ == '__main__':
    asyncio.run(interactive_agent(max_depth=1, save_logs=True))

