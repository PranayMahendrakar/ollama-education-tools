"""Tool 9: Teaching Style Compatibility Checker - Match teaching and learning styles."""

from .base import console, chat, get_multiline_input, display_result, Prompt

SYSTEM_PROMPT = """You are an expert in learning styles and educational psychology."""

def run():
    console.print("[bold cyan]🎓 Teaching Style Compatibility Checker[/bold cyan]\n")
    
    console.print("[yellow]Describe your learning preferences:[/yellow]")
    preferences = get_multiline_input("Enter preferences (type 'END' when done):")
    
    prompt = f"""Analyze learning style compatibility:

Preferences: {preferences}

1. 🎯 YOUR LEARNING STYLE
   - Primary style
   - Secondary styles

2. 📚 IDEAL TEACHING APPROACHES
   - What works best for you

3. ⚠️ CHALLENGING STYLES
   - What might be difficult
   - How to adapt

4. 💡 ADAPTATION STRATEGIES
   - Making any style work

5. 🗣️ COMMUNICATION TIPS
   - How to talk to instructors

6. 📝 SELF-ADVOCACY GUIDE"""

    result = chat(prompt, SYSTEM_PROMPT)
    display_result("🎓 Style Compatibility", result, "magenta")

if __name__ == "__main__":
    run()
