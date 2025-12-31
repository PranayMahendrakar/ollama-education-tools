"""Tool 7: Academic Progress Tracker - Track and analyze learning progress."""

from .base import console, chat, get_multiline_input, display_result, Prompt

SYSTEM_PROMPT = """You are an expert in educational assessment and progress monitoring."""

def run():
    console.print("[bold cyan]📊 Academic Progress Tracker[/bold cyan]\n")
    
    console.print("[yellow]Describe current academic status:[/yellow]")
    status = get_multiline_input("Enter info (type 'END' when done):")
    
    prompt = f"""Analyze academic progress:

Status: {status}

1. 📊 PROGRESS ANALYSIS
   - Strengths
   - Areas for growth

2. 🎯 GOAL SETTING
   - Short-term goals
   - Long-term goals

3. 📅 ACTION PLAN
   - Weekly targets
   - Study strategies

4. 📈 TRACKING METRICS
   - What to measure
   - How to track

5. 💪 MOTIVATION STRATEGIES
6. 🆘 WHEN TO SEEK HELP"""

    result = chat(prompt, SYSTEM_PROMPT)
    display_result("📊 Progress Tracking", result, "green")

if __name__ == "__main__":
    run()
