"""Tool 10: Collaborative Problem Solver - Facilitate group problem-solving."""

from .base import console, chat, get_multiline_input, display_result, Prompt

SYSTEM_PROMPT = """You are an expert facilitator for collaborative learning and problem-solving."""

def run():
    console.print("[bold cyan]🤝 Collaborative Problem Solver[/bold cyan]\n")
    
    mode = Prompt.ask("[green]Mode[/green]",
                     choices=["structure-problem", "facilitate-discussion", "assign-roles", "synthesize"],
                     default="structure-problem")
    
    if mode == "structure-problem":
        console.print("\n[yellow]Describe the problem:[/yellow]")
        problem = get_multiline_input("Enter problem (type 'END' when done):")
        group_size = Prompt.ask("[green]Group size[/green]", default="4")
        
        prompt = f"""Structure collaborative problem-solving:

Problem: {problem}
Group size: {group_size}

1. 🎯 PROBLEM BREAKDOWN
   - Key components
   - Sub-problems

2. 👥 ROLE ASSIGNMENTS
   - Roles for {group_size} people
   - Responsibilities

3. 📋 PROCESS STEPS
   - Phase 1: Understanding
   - Phase 2: Brainstorming
   - Phase 3: Evaluation
   - Phase 4: Solution

4. ⏱️ TIME ALLOCATION
5. 📊 DELIVERABLES
6. 💡 FACILITATION TIPS"""

    elif mode == "facilitate-discussion":
        topic = Prompt.ask("[green]Discussion topic[/green]")
        prompt = f"""Facilitate group discussion on: {topic}

1. 🎯 DISCUSSION OBJECTIVES
2. ❓ KEY QUESTIONS
3. 🔄 DISCUSSION STRUCTURE
4. 🤔 PROMPTS FOR DEEPER THINKING
5. ✅ CONSENSUS-BUILDING"""

    elif mode == "assign-roles":
        console.print("\n[yellow]Describe team members:[/yellow]")
        team = get_multiline_input("Enter team info (type 'END' when done):")
        
        prompt = f"""Assign collaborative roles:

Team: {team}

1. 👤 ROLE DEFINITIONS
   - Facilitator
   - Recorder
   - Timekeeper
   - Devil's advocate
   - Synthesizer

2. 🎯 ASSIGNMENTS
3. 📋 ROLE RESPONSIBILITIES
4. 🔄 ROTATION SCHEDULE"""

    else:  # synthesize
        console.print("\n[yellow]Enter the different perspectives/ideas:[/yellow]")
        ideas = get_multiline_input("Enter ideas (type 'END' when done):")
        
        prompt = f"""Synthesize group contributions:

Ideas: {ideas}

1. 🔗 COMMON THEMES
2. 💡 UNIQUE CONTRIBUTIONS
3. ⚡ POINTS OF TENSION
4. 🎯 SYNTHESIZED SOLUTION
5. ➡️ NEXT STEPS"""

    result = chat(prompt, SYSTEM_PROMPT)
    display_result("🤝 Collaborative Problem Solving", result, "green")

if __name__ == "__main__":
    run()
