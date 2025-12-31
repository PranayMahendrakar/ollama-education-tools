"""Tool 4: Educational Game Content Creator - Create educational game content."""

from .base import console, chat, get_multiline_input, display_result, Prompt

SYSTEM_PROMPT = """You are an expert in gamification and educational game design."""

def run():
    console.print("[bold cyan]🎮 Educational Game Content Creator[/bold cyan]\n")
    
    subject = Prompt.ask("[green]Subject[/green]")
    topic = Prompt.ask("[green]Topic to teach[/green]")
    game_type = Prompt.ask("[green]Game type[/green]",
                          choices=["quiz", "matching", "adventure", "puzzle", "trivia"],
                          default="quiz")
    
    prompt = f"""Create educational game content:

Subject: {subject}
Topic: {topic}
Game Type: {game_type}

1. 🎯 LEARNING OBJECTIVES
2. 🎮 GAME MECHANICS
3. 📝 CONTENT/QUESTIONS (10+)
4. 🏆 SCORING SYSTEM
5. 📈 DIFFICULTY PROGRESSION
6. 🎨 THEME SUGGESTIONS
7. 💡 ENGAGEMENT TIPS"""

    result = chat(prompt, SYSTEM_PROMPT)
    display_result("🎮 Educational Game", result, "magenta")

if __name__ == "__main__":
    run()
