"""Tool 3: Textbook Chapter Summarizer - Create chapter summaries and study guides."""

from .base import console, chat, get_multiline_input, display_result, Prompt

SYSTEM_PROMPT = """You are an expert at creating concise, effective study materials."""

def run():
    console.print("[bold cyan]📖 Textbook Chapter Summarizer[/bold cyan]\n")
    
    console.print("[yellow]Paste the chapter content or describe it:[/yellow]")
    content = get_multiline_input("Enter content (type 'END' when done):")
    
    output_type = Prompt.ask("[green]Output type[/green]",
                            choices=["summary", "study-guide", "flashcards", "all"],
                            default="summary")
    
    prompt = f"""Summarize chapter content:

Content: {content}
Output: {output_type}

1. 📋 KEY CONCEPTS
2. 📝 SUMMARY
3. 🔑 VOCABULARY
4. ❓ REVIEW QUESTIONS
5. 🔗 CONNECTIONS
6. 💡 STUDY TIPS"""

    result = chat(prompt, SYSTEM_PROMPT)
    display_result("📖 Chapter Summary", result, "cyan")

if __name__ == "__main__":
    run()
