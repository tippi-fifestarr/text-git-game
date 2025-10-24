#!/usr/bin/env python3
"""
GIT QUEST: A Text Adventure for Learning Git
Learn git commands through an interactive story!
"""

import os
import subprocess
import json
from pathlib import Path

# === GAME SETTINGS ===
SAVE_FILE = "game_save.json"
PRACTICE_REPO = "quest_repository"

# === COLOR CODES for pretty terminal output ===
class Colors:
    """ANSI color codes to make the game look nice"""
    HEADER = '\033[95m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    END = '\033[0m'  # Reset to default color
    BOLD = '\033[1m'

# === HELPER FUNCTIONS ===

def print_colored(text, color=Colors.END):
    """Print text with color"""
    print(f"{color}{text}{Colors.END}")

def print_header(text):
    """Print a fancy header"""
    print("\n" + "="*60)
    print_colored(text.center(60), Colors.BOLD + Colors.CYAN)
    print("="*60 + "\n")

def print_story(text):
    """Print story text in a nice format"""
    print_colored(f"\n{text}\n", Colors.BLUE)

def print_success(text):
    """Print success messages"""
    print_colored(f"✓ {text}", Colors.GREEN)

def print_error(text):
    """Print error messages"""
    print_colored(f"✗ {text}", Colors.RED)

def print_hint(text):
    """Print helpful hints"""
    print_colored(f"💡 Hint: {text}", Colors.YELLOW)

def wait_for_enter():
    """Pause and wait for user to press Enter"""
    input(f"\n{Colors.YELLOW}Press Enter to continue...{Colors.END}")

def clear_screen():
    """Clear the terminal screen"""
    os.system('clear' if os.name != 'nt' else 'cls')

def run_command(command, cwd=None):
    """
    Run a shell command and return the result
    cwd = current working directory (where to run the command)
    """
    try:
        result = subprocess.run(
            command,
            shell=True,
            cwd=cwd,
            capture_output=True,
            text=True
        )
        return result.returncode, result.stdout, result.stderr
    except Exception as e:
        return 1, "", str(e)

def check_git_command(command, expected_in_output=None, cwd=None):
    """
    Check if a git command was successful
    expected_in_output: optional text that should appear in the output
    """
    returncode, stdout, stderr = run_command(command, cwd)

    if returncode == 0:
        if expected_in_output:
            combined_output = stdout + stderr
            if expected_in_output.lower() in combined_output.lower():
                return True, stdout + stderr
            else:
                return False, stdout + stderr
        return True, stdout + stderr
    else:
        return False, stderr

# === SAVE/LOAD FUNCTIONS ===

def save_progress(chapter):
    """Save the player's progress to a file"""
    save_data = {"current_chapter": chapter}
    with open(SAVE_FILE, 'w') as f:
        json.dump(save_data, f)
    print_success("Progress saved!")

def load_progress():
    """Load the player's progress from a file"""
    if os.path.exists(SAVE_FILE):
        try:
            with open(SAVE_FILE, 'r') as f:
                save_data = json.load(f)
                return save_data.get("current_chapter", 0)
        except:
            return 0
    return 0

# === GAME CHAPTERS ===

def introduction():
    """Introduction to the game"""
    clear_screen()
    print_header("GIT QUEST")

    print_story("""
Welcome, brave developer! You've stumbled upon an ancient repository,
lost to time and forgotten by the coding world. Legend says it contains
the most valuable code ever written...

But there's a problem: the repository is locked, protected by git magic.
Only by mastering the sacred commands of git can you unlock its secrets
and claim the treasure within.

Your journey begins now. Are you ready to become a git master?
    """)

    wait_for_enter()

    # Quick terminal tutorial
    clear_screen()
    print_header("QUICK TERMINAL BASICS")

    print_story("""
Before we begin, let's learn some terminal basics:

• The TERMINAL (or command line) is where you type commands
• When you type a command and press Enter, the computer executes it
• In this game, you'll type REAL git commands that actually work!
• Don't worry - we'll guide you through every step

Let's verify git is working on your computer...
    """)

    returncode, stdout, stderr = run_command("git --version")
    if returncode == 0:
        print_success(f"Git is installed! {stdout.strip()}")
    else:
        print_error("Git might not be installed. This game needs git to work!")
        return False

    wait_for_enter()
    return True

def chapter_1():
    """Chapter 1: The Beginning - Learn git init"""
    clear_screen()
    print_header("CHAPTER 1: THE BEGINNING")

    print_story("""
You stand before the entrance to the ancient repository. The path forward
is blocked by a magical barrier. A inscription on the ground reads:

    "To begin the journey, you must first CREATE.
     Speak the words: git init"

Git repositories don't exist until you create them. The command 'git init'
initializes a new git repository - it's always the first step!
    """)

    # Create the practice repository directory
    repo_path = Path(PRACTICE_REPO)
    if repo_path.exists():
        print_colored(f"\n(Using existing practice repository: {PRACTICE_REPO})", Colors.YELLOW)
    else:
        print_colored(f"\nI've prepared a directory called '{PRACTICE_REPO}' for you to practice in.", Colors.YELLOW)
        repo_path.mkdir(exist_ok=True)

    print(f"\n{Colors.BOLD}YOUR CHALLENGE:{Colors.END}")
    print(f"Navigate to the {PRACTICE_REPO} directory and initialize a git repository.")
    print("\nThe commands you need:")
    print(f"  cd {PRACTICE_REPO}")
    print(f"  git init")

    print_hint("Type the commands in YOUR terminal (not here in the game)")
    print_hint("After running the commands, come back here")

    input(f"\n{Colors.YELLOW}Press Enter when you've run the commands...{Colors.END}")

    # Check if they did it
    if os.path.exists(repo_path / ".git"):
        clear_screen()
        print_success("Amazing! You've initialized your first git repository!")

        print_story("""
The barrier shimmers and fades away. You step forward into the repository.

A warm light fills the space. You feel the power of git flowing through you.
You've taken your first step on the path to mastery!

What is a git repository? It's a special folder that git tracks. The '.git'
folder (hidden) contains all the history and magic that makes git work.
        """)

        wait_for_enter()
        return True
    else:
        print_error(f"Hmm, I don't see a git repository in {PRACTICE_REPO} yet.")
        print("Let's try again! Remember:")
        print(f"  1. cd {PRACTICE_REPO}")
        print(f"  2. git init")
        wait_for_enter()
        return False

def chapter_2():
    """Chapter 2: Tracking Changes - Learn status, add, commit"""
    clear_screen()
    print_header("CHAPTER 2: TRACKING CHANGES")

    print_story("""
As you venture deeper into the repository, you find a chamber with three
mystical crystals floating in the air:

🔮 The Crystal of STATUS - reveals what git sees
🔮 The Crystal of ADD - marks files for tracking
🔮 The Crystal of COMMIT - saves changes forever

To proceed, you must learn to use all three crystals together.
    """)

    wait_for_enter()

    # === PART 1: Create a file and check status ===
    clear_screen()
    print_header("PART 1: THE CRYSTAL OF STATUS")

    print_story("""
First, let's create a file in your repository. A repository is nothing
without files to track!

I'll create a file called 'story.txt' for you with some content.
    """)

    repo_path = Path(PRACTICE_REPO)
    story_file = repo_path / "story.txt"

    with open(story_file, 'w') as f:
        f.write("Chapter 1: The adventure begins...\n")

    print_success(f"Created {story_file}")

    print_story("""
Now, use the Crystal of STATUS to see what git thinks about this new file.

The command 'git status' shows you:
• Which files have changed
• Which files are being tracked
• What's ready to be committed
    """)

    print(f"\n{Colors.BOLD}YOUR CHALLENGE:{Colors.END}")
    print(f"1. Make sure you're in the {PRACTICE_REPO} directory")
    print(f"2. Run: git status")
    print(f"3. Read the output carefully!")

    input(f"\n{Colors.YELLOW}Press Enter when you've run 'git status'...{Colors.END}")

    # === PART 2: Add the file ===
    clear_screen()
    print_header("PART 2: THE CRYSTAL OF ADD")

    print_story("""
You saw that story.txt is "untracked" - git sees it, but isn't watching it yet.

The Crystal of ADD lets you tell git: "Hey, pay attention to this file!"

The command is: git add <filename>
Or to add everything: git add .
    """)

    print(f"\n{Colors.BOLD}YOUR CHALLENGE:{Colors.END}")
    print(f"Run: git add story.txt")
    print(f"\nThen run 'git status' again to see what changed!")

    input(f"\n{Colors.YELLOW}Press Enter when you've added the file...{Colors.END}")

    # === PART 3: Commit the file ===
    clear_screen()
    print_header("PART 3: THE CRYSTAL OF COMMIT")

    print_story("""
Perfect! The file is now in the "staging area" - ready to be committed.

The Crystal of COMMIT saves your changes permanently in git's history.
Every commit needs a MESSAGE describing what you did.

The command is: git commit -m "your message here"

Messages should be clear and descriptive, like:
• "Add initial story file"
• "Fix bug in login system"
• "Update README with new instructions"
    """)

    print(f"\n{Colors.BOLD}YOUR CHALLENGE:{Colors.END}")
    print(f'Run: git commit -m "Add story beginning"')

    input(f"\n{Colors.YELLOW}Press Enter when you've made your first commit...{Colors.END}")

    # Check if they did it
    returncode, stdout, stderr = run_command("git log --oneline", cwd=PRACTICE_REPO)

    if returncode == 0 and stdout.strip():
        clear_screen()
        print_success("INCREDIBLE! You've made your first commit!")

        print_story("""
The three crystals glow brightly and merge into one. The chamber fills
with light. You now understand the sacred cycle of git:

    1. Make changes to files
    2. git status (check what changed)
    3. git add (stage the changes)
    4. git commit (save forever)

This is the foundation of version control. You've preserved a moment in
time that you can return to whenever you want!
        """)

        print_colored("\nYour commit history:", Colors.BOLD)
        print(stdout)

        wait_for_enter()
        return True
    else:
        print_error("Hmm, I don't see any commits yet.")
        print("Remember the command: git commit -m \"your message\"")
        wait_for_enter()
        return False

def chapter_3():
    """Chapter 3: Time Travel - Learn git log and diff"""
    clear_screen()
    print_header("CHAPTER 3: TIME TRAVEL")

    print_story("""
You discover a mystical mirror that shows reflections of the past.
This is the power of git's HISTORY.

Every commit you make is a snapshot in time. Git remembers everything!

The command 'git log' shows your commit history - every change ever made.
    """)

    print(f"\n{Colors.BOLD}YOUR CHALLENGE:{Colors.END}")
    print(f"Run: git log")
    print(f"\nYou'll see your commits with details like:")
    print(f"• Commit ID (a unique identifier)")
    print(f"• Author (that's you!)")
    print(f"• Date and time")
    print(f"• Commit message")

    input(f"\n{Colors.YELLOW}Press Enter after viewing your history...{Colors.END}")

    # Let's make another change
    clear_screen()
    print_story("""
Now let's create more history! I'll add more content to your story.txt file.
    """)

    repo_path = Path(PRACTICE_REPO)
    story_file = repo_path / "story.txt"

    with open(story_file, 'a') as f:
        f.write("Chapter 2: The developer learns git...\n")
        f.write("Chapter 3: Mastery is within reach...\n")

    print_success("I've added more chapters to story.txt")

    print_story("""
Now here's something cool - you can see EXACTLY what changed!

The command 'git diff' shows the differences between your current files
and the last commit. It's like a highlighter for your changes.
    """)

    print(f"\n{Colors.BOLD}YOUR CHALLENGE:{Colors.END}")
    print(f"1. Run: git diff")
    print(f"   (You'll see the new lines marked with + signs)")
    print(f"2. Run: git status")
    print(f"   (See that story.txt is modified)")
    print(f"3. Run: git add story.txt")
    print(f'4. Run: git commit -m "Add more chapters"')
    print(f"5. Run: git log")
    print(f"   (See your new commit!)")

    input(f"\n{Colors.YELLOW}Press Enter when you've completed all steps...{Colors.END}")

    # Check if they have 2+ commits
    returncode, stdout, stderr = run_command("git log --oneline", cwd=PRACTICE_REPO)

    if returncode == 0:
        commit_count = len(stdout.strip().split('\n'))
        if commit_count >= 2:
            clear_screen()
            print_success("MAGNIFICENT! You're building a real history!")

            print_story("""
The mirror glows with power. You now understand that git is a TIME MACHINE:

• 'git log' shows where you've been
• 'git diff' shows what you've changed
• Every commit is a save point you can return to

Your repository is becoming powerful. The treasure draws near...
            """)

            print_colored("\nYour commit history:", Colors.BOLD)
            print(stdout)

            wait_for_enter()
            return True

    print_error("I see you're still working on it. No problem!")
    print("Take your time to complete all the steps.")
    wait_for_enter()
    return False

def victory():
    """Victory screen"""
    clear_screen()
    print_header("🏆 VICTORY! 🏆")

    print_story("""
Congratulations, brave developer! You've completed Git Quest and learned
the fundamental commands of git:

✓ git init     - Create a new repository
✓ git status   - Check what's changed
✓ git add      - Stage files for commit
✓ git commit   - Save changes forever
✓ git log      - View commit history
✓ git diff     - See what changed

You now have the power to:
• Track every change in your code
• Never lose work again
• Collaborate with other developers
• Travel through your project's history

The ancient repository opens, revealing its treasure: KNOWLEDGE.
You are now a git apprentice, ready to continue your journey!
    """)

    print_colored("\n" + "="*60, Colors.GREEN)
    print_colored("WHAT'S NEXT?".center(60), Colors.BOLD + Colors.GREEN)
    print_colored("="*60, Colors.GREEN)

    print("""
• Practice these commands in your own projects
• Learn about branches (git branch, git checkout, git merge)
• Explore GitHub or GitLab to share your code
• Keep learning - git is a powerful tool!

Thank you for playing Git Quest!
    """)

    # Clean up save file
    if os.path.exists(SAVE_FILE):
        os.remove(SAVE_FILE)

# === MAIN GAME LOOP ===

def main():
    """Main game function"""
    print_header("Starting Git Quest...")

    # Check if there's a saved game
    current_chapter = load_progress()

    if current_chapter > 0:
        print(f"Found saved progress at Chapter {current_chapter}")
        resume = input("Resume from save? (y/n): ").lower().strip()
        if resume != 'y':
            current_chapter = 0

    # Run the game chapters
    chapters = [
        introduction,
        chapter_1,
        chapter_2,
        chapter_3,
    ]

    # Start from saved chapter or beginning
    for i in range(current_chapter, len(chapters)):
        success = chapters[i]()

        if not success and i > 0:  # Introduction can't fail
            print("\nLet's try this chapter again!")
            wait_for_enter()
            continue

        # Save progress after each chapter
        if i < len(chapters) - 1:  # Don't save after last chapter
            save_progress(i + 1)

    # Victory!
    victory()

# === START THE GAME ===
if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nGame interrupted. Your progress has been saved!")
        print("Run the game again to continue where you left off.")
    except Exception as e:
        print_error(f"\nOops! Something went wrong: {e}")
        print("Don't worry - this is a good chance to learn debugging!")
