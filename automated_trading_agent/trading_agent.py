from strands import Agent
from strands.models.ollama import OllamaModel
from strands.tools import tool
import yfinance as yf




# Create an Ollama model instance
ollama_model = OllamaModel(
    host="http://localhost:11434",  # Ollama server address
    model_id="llama3.1"               # Specify which model to use
)

@tool
def add_numbers(a: float, b:float) -> float:
    return a + b

@tool
def get_stock_price(ticker: str) -> float:
    stock = yf.Ticker(ticker)
    price = stock.info['regularMarketPrice']
    return price
# Create an agent using the Ollama model
agent = Agent(model=ollama_model,tools=[add_numbers, get_stock_price])
# Use the agent
agent("what is the stock price of TSLA")