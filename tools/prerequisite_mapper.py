"""Tool 6: Concept Prerequisite Mapper - Map learning prerequisites."""

from .base import console, chat, get_multiline_input, display_result, Prompt

SYSTEM_PROMPT = """You are an expert in curriculum design and learning progression."""

def run():
    console.print("[bold cyan]🗺️ Concept Prerequisite Mapper[/bold cyan]\n")
    
    subject = Prompt.ask("[green]Subject area[/green]")
    target_concept = Prompt.ask("[green]Target concept to learn[/green]")
    
    prompt = f"""Map prerequisites for learning:

Subject: {subject}
Target: {target_concept}

1. 🎯 TARGET CONCEPT
   - Definition
   - Why it matters

2. 📋 PREREQUISITE CHAIN
   Level 1 (foundational):
   Level 2 (intermediate):
   Level 3 (advanced):

3. 🗺️ VISUAL MAP (ASCII)
   [Concept relationships]

4. ✅ READINESS CHECKLIST
   - Skills needed

5. 📚 LEARNING PATH
   - Recommended sequence

6. 🔗 RELATED CONCEPTS"""

    result = chat(prompt, SYSTEM_PROMPT)
    display_result("🗺️ Prerequisite Map", result, "blue")

if __name__ == "__main__":
    run()
