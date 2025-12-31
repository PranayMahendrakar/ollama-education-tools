"""Tool 1: Virtual Lab Assistant - Guide through virtual lab experiments."""

from .base import console, chat, get_multiline_input, display_result, Prompt

SYSTEM_PROMPT = """You are an expert lab instructor guiding virtual experiments."""

def run():
    console.print("[bold cyan]🔬 Virtual Lab Assistant[/bold cyan]\n")
    
    subject = Prompt.ask("[green]Subject area[/green]",
                        choices=["chemistry", "physics", "biology", "engineering"],
                        default="chemistry")
    experiment = Prompt.ask("[green]Experiment or concept[/green]")
    
    prompt = f"""Guide virtual lab experiment:

Subject: {subject}
Experiment: {experiment}

1. 🎯 LEARNING OBJECTIVES
2. 📋 MATERIALS & SETUP
3. 🔬 STEP-BY-STEP PROCEDURE
4. 📊 DATA COLLECTION GUIDE
5. 📈 ANALYSIS INSTRUCTIONS
6. ❓ DISCUSSION QUESTIONS
7. ⚠️ SAFETY CONSIDERATIONS
8. 🔗 REAL-WORLD CONNECTIONS"""

    result = chat(prompt, SYSTEM_PROMPT)
    display_result("🔬 Virtual Lab", result, "blue")

if __name__ == "__main__":
    run()
