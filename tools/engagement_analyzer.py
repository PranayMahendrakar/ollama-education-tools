"""Tool 8: Student Engagement Analyzer - Analyze and improve engagement."""

from .base import console, chat, get_multiline_input, display_result, Prompt

SYSTEM_PROMPT = """You are an expert in student engagement and active learning strategies."""

def run():
    console.print("[bold cyan]💡 Student Engagement Analyzer[/bold cyan]\n")
    
    context = Prompt.ask("[green]Context[/green]",
                        choices=["classroom", "online", "hybrid", "self-study"],
                        default="classroom")
    subject = Prompt.ask("[green]Subject area[/green]")
    
    prompt = f"""Analyze and improve student engagement:

Context: {context}
Subject: {subject}

1. 🔍 ENGAGEMENT FACTORS
   - What drives engagement
   - Common barriers

2. 📊 ASSESSMENT METHODS
   - How to measure engagement

3. 💡 ACTIVE LEARNING STRATEGIES
   - Specific techniques

4. 🎯 INTERVENTION IDEAS
   - For low engagement
   - For maintaining high engagement

5. 📱 TECHNOLOGY TOOLS
   - Apps and platforms

6. 📈 IMPROVEMENT PLAN"""

    result = chat(prompt, SYSTEM_PROMPT)
    display_result("💡 Engagement Analysis", result, "cyan")

if __name__ == "__main__":
    run()
