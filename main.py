import os
from dotenv import load_dotenv
from openai import OpenAI
from rich.console import Console
from rich.markdown import Markdown
from rich.panel import Panel
from rich.prompt import Prompt
from rich.status import Status

# Load environment variables
load_dotenv()
console = Console()

# Read values from .env
BASE_URL = os.getenv("OLLAMA_BASE_URL")
API_KEY = os.getenv("OLLAMA_API_KEY") or "ollama"
MODEL = os.getenv("OLLAMA_MODEL")
SYSTEM_PROMPT = os.getenv("SYSTEM_PROMPT")

# Initialize client
client = OpenAI(base_url=BASE_URL, api_key=API_KEY)

# UI header
console.print(Panel.fit(f"[bold cyan]Local Ollama Chat — {MODEL}[/bold cyan]", border_style="cyan"))

while True:
    user_input = Prompt.ask("[bold green]You[/bold green]")
    if user_input.lower() in {"exit", "quit"}:
        console.print("[red]Session ended.[/red]")
        break

    with Status("[bold yellow]Thinking...[/bold yellow]", spinner="dots", spinner_style="yellow"):
        response = client.chat.completions.create(
            model=MODEL,
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": user_input},
            ],
        )

    reply = response.choices[0].message.content
    console.print(Markdown(reply))
