"""Tool 5: Interactive Timeline Builder - Build educational timelines."""

from .base import console, chat, get_multiline_input, display_result, Prompt

SYSTEM_PROMPT = """You are an expert in historical education and visual learning."""

def run():
    console.print("[bold cyan]📅 Interactive Timeline Builder[/bold cyan]\n")
    
    topic = Prompt.ask("[green]Timeline topic[/green]")
    time_span = Prompt.ask("[green]Time span[/green]", default="unspecified")
    
    prompt = f"""Build interactive timeline:

Topic: {topic}
Span: {time_span}

1. 📅 TIMELINE EVENTS (10-15)
   Date | Event | Significance | Media suggestion

2. 🔗 CONNECTIONS
   - Cause and effect links

3. 🎯 KEY TURNING POINTS

4. 💡 INTERACTIVE ELEMENTS
   - Quiz questions
   - Exploration prompts

5. 📚 DEEPER DIVE TOPICS"""

    result = chat(prompt, SYSTEM_PROMPT)
    display_result("📅 Timeline", result, "yellow")

if __name__ == "__main__":
    run()
