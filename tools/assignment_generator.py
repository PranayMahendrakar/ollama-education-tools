"""Tool 2: Personalized Assignment Generator - Create customized assignments."""

from .base import console, chat, get_multiline_input, display_result, Prompt

SYSTEM_PROMPT = """You are an expert educator creating personalized learning assignments."""

def run():
    console.print("[bold cyan]📝 Personalized Assignment Generator[/bold cyan]\n")
    
    subject = Prompt.ask("[green]Subject[/green]")
    topic = Prompt.ask("[green]Topic[/green]")
    level = Prompt.ask("[green]Student level[/green]",
                      choices=["beginner", "intermediate", "advanced"],
                      default="intermediate")
    learning_style = Prompt.ask("[green]Learning style preference[/green]",
                               choices=["visual", "reading", "hands-on", "mixed"],
                               default="mixed")
    
    prompt = f"""Generate personalized assignment:

Subject: {subject}
Topic: {topic}
Level: {level}
Learning Style: {learning_style}

1. 📋 ASSIGNMENT OVERVIEW
2. 🎯 LEARNING OBJECTIVES
3. 📝 MAIN TASKS (differentiated)
4. 🎨 CREATIVE OPTIONS
5. 📊 ASSESSMENT RUBRIC
6. 💡 EXTENSION ACTIVITIES
7. 📚 RESOURCES"""

    result = chat(prompt, SYSTEM_PROMPT)
    display_result("📝 Personalized Assignment", result, "green")

if __name__ == "__main__":
    run()
