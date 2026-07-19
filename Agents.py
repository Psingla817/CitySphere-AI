# ============================
# Loading Libraries
# ============================

import os
import requests

from dotenv import load_dotenv
from rich import print
from tavily import TavilyClient

from langchain_core.tools import tool
from langchain_core.messages import HumanMessage, ToolMessage
from langchain_mistralai import ChatMistralAI
from langchain.agents import create_agent

load_dotenv()


# ============================
# Weather Tool
# ============================

@tool
def get_weather(location: str) -> str:
    """
    Get the current weather for a given location.
    """

    api_key = os.getenv("OPENWEATHER_API_KEY")

    if not api_key:
        return "Weather API key is not set."

    url = (
        f"https://api.openweathermap.org/data/2.5/weather"
        f"?q={location}&appid={api_key}&units=metric"
    )

    response = requests.get(url)

    if response.status_code == 200:

        data = response.json()

        location_name = data["name"]
        country = data["sys"]["country"]
        temp_c = data["main"]["temp"]
        condition = data["weather"][0]["description"]
        humidity = data["main"]["humidity"]

        return (
            f"The current temperature in {location_name}, {country} "
            f"is {temp_c}°C with {condition}. "
            f"Humidity is {humidity}%."
        )

    return "Failed to retrieve weather data."


# ============================
# News Tool
# ============================

tavily_client = TavilyClient(
    api_key=os.getenv("TAVILY_API_KEY")
)


@tool
def get_news(city: str) -> str:
    """
    Get the latest news articles based on a city.
    """

    response = tavily_client.search(
        query=f"latest news in {city}",
        search_depth="basic",
        max_results=3,
    )

    results = response.get("results", [])

    if not results:
        return f"No news articles found for '{city}'."

    news_list = []

    for result in results:

        title = result.get("title", "")
        url = result.get("url", "")
        snippet = result.get("content", "")

        news_list.append(
            f"📰 {title}\n"
            f"🔗 {url}\n"
            f"✍️ {snippet[:120]}..."
        )

    return (
        f"Latest news articles for '{city}':\n\n"
        + "\n\n".join(news_list)
    )


# ============================
# LLM Initialization
# ============================

llm = ChatMistralAI(
    model="mistral-small-2506"
)

agent = create_agent(
    llm,
    tools=[get_weather, get_news],
    system_prompt="""
    You are a helpful AI city assistant.
    Answer weather and latest news questions.
    Use the tools whenever required.
    """
)

def ask_agent(question):
    result = agent.invoke(
        {
            "messages": [
                {
                    "role": "user",
                    "content": question
                }
            ]
        }
    )

    return result["messages"][-1].content
