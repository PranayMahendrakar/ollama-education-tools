#!/usr/bin/env python3
"""Ollama Education Innovation Tools - 10 AI-Powered Educational Assistants"""

import sys
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.prompt import IntPrompt

console = Console()

TOOLS = {
    1: ("Virtual Lab Assistant", "tools.virtual_lab", "Guide virtual experiments"),
    2: ("Personalized Assignment Generator", "tools.assignment_generator", "Create custom assignments"),
    3: ("Textbook Chapter Summarizer", "tools.chapter_summarizer", "Summarize textbook content"),
    4: ("Educational Game Content Creator", "tools.game_creator", "Create educational games"),
    5: ("Interactive Timeline Builder", "tools.timeline_builder", "Build interactive timelines"),
    6: ("Concept Prerequisite Mapper", "tools.prerequisite_mapper", "Map learning prerequisites"),
    7: ("Academic Progress Tracker", "tools.progress_tracker", "Track learning progress"),
    8: ("Student Engagement Analyzer", "tools.engagement_analyzer", "Analyze engagement"),
    9: ("Teaching Style Compatibility Checker", "tools.style_checker", "Check teaching compatibility"),
    10: ("Collaborative Problem Solver", "tools.problem_solver", "Facilitate group problem-solving"),
}

def show_menu():
    console.clear()
    console.print(Panel.fit("[bold cyan]🎓 Ollama Education Innovation Tools[/bold cyan]\n[dim]10 AI-Powered Educational Assistants[/dim]", border_style="cyan"))
    table = Table(show_header=True, header_style="bold magenta")
    table.add_column("#", style="cyan", width=4)
    table.add_column("Tool", style="green", width=38)
    table.add_column("Description", style="dim")
    for num, (name, _, desc) in TOOLS.items():
        table.add_row(str(num), name, desc)
    table.add_row("0", "Exit", "Quit")
    console.print(table)

def run_tool(choice: int):
    if choice == 0:
        console.print("[yellow]Goodbye! Keep learning! 🎓[/yellow]")
        sys.exit(0)
    if choice not in TOOLS:
        console.print("[red]Invalid choice.[/red]")
        return
    name, module_path, _ = TOOLS[choice]
    console.print(f"\n[bold green]Starting {name}...[/bold green]\n")
    try:
        module = __import__(module_path, fromlist=['run'])
        module.run()
    except Exception as e:
        console.print(f"[red]Error: {e}[/red]")
    console.print("\n[dim]Press Enter to continue...[/dim]")
    input()

def main():
    try:
        import ollama
        ollama.list()
    except:
        console.print("[red]Ollama not running. Run: ollama serve[/red]")
        sys.exit(1)
    while True:
        show_menu()
        try:
            choice = IntPrompt.ask("Select", default=0)
            run_tool(choice)
        except KeyboardInterrupt:
            break

if __name__ == "__main__":
    main()
