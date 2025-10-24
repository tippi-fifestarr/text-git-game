# 🎮 Git Quest: A Text Adventure for Learning Git

Learn git commands through an interactive text adventure game! Perfect for complete beginners.

## What You'll Learn

By playing this game, you'll master the fundamental git commands:

- `git init` - Create a new repository
- `git status` - Check what's changed
- `git add` - Stage files for commit
- `git commit` - Save changes permanently
- `git log` - View commit history
- `git diff` - See what changed

## Requirements

- Python 3 (you have 3.11.11 ✓)
- Git (you have 2.39.3 ✓)
- A terminal/command line

## How to Play

### Step 1: Start the game

Open your terminal and run:

```bash
python3 git_quest.py
```

### Step 2: Follow the story

The game will guide you through a story where you learn git commands. Read carefully!

### Step 3: Use REAL git commands

When the game gives you a challenge, you'll type the commands in YOUR terminal (the same window where you started the game, or a second terminal window). The game teaches you real git - not a simulation!

### Step 4: Learn by doing

The game creates a practice repository called `quest_repository` where you can safely practice git commands without breaking anything.

## Example Gameplay

```
==========================================================
                      CHAPTER 1: THE BEGINNING
==========================================================

You stand before the entrance to the ancient repository...

YOUR CHALLENGE:
Navigate to the quest_repository directory and initialize a git repository.

The commands you need:
  cd quest_repository
  git init

💡 Hint: Type the commands in YOUR terminal (not here in the game)
```

Then you actually do it:
```bash
cd quest_repository
git init
```

Come back to the game and press Enter to continue!

## Tips for Playing

1. **Read everything** - The game explains concepts as you go
2. **Take your time** - There's no rush, learn at your own pace
3. **Experiment** - You can't break anything! The practice repository is safe
4. **Your progress is saved** - You can quit anytime and resume later
5. **Keep both windows visible** - It helps to see the game and your terminal at the same time

## What Happens When You Play?

- The game creates a folder called `quest_repository` for practice
- You'll create files and make commits in that folder
- Your progress is saved in `game_save.json`
- Everything you do is REAL git - you're learning the actual tool!

## Troubleshooting

**"I don't know how to use the terminal"**
- No problem! The game teaches you step by step
- Just type the commands exactly as shown
- Press Enter after each command

**"I made a mistake"**
- That's okay! Mistakes are how we learn
- You can always delete the `quest_repository` folder and start over
- The game will guide you through fixing issues

**"The game says I didn't complete a step"**
- Double-check that you're in the right directory (`quest_repository`)
- Make sure you typed the command exactly as shown
- Read any error messages - they often tell you what's wrong

**"How do I quit?"**
- Press `Ctrl+C` to quit anytime
- Your progress is automatically saved
- Run `python3 git_quest.py` again to resume

## After You Finish

Once you complete the game, you'll know enough git to:
- Start tracking your own coding projects
- Understand git tutorials and documentation
- Explore more advanced git features
- Use GitHub or GitLab

The `quest_repository` folder contains your practice work - keep it as a reference!

## What's Next?

After mastering these basics, you can learn:
- **Branches** - Work on features separately
- **Merging** - Combine different branches
- **Remote repositories** - Share code on GitHub
- **Collaboration** - Work with other developers

## Files in This Project

- `git_quest.py` - The main game file (you can read the code to learn Python too!)
- `README.md` - This file
- `quest_repository/` - Created when you play (your practice area)
- `game_save.json` - Created when you play (saves your progress)

## Have Fun!

Remember: The best way to learn coding is by doing. Don't be afraid to experiment and make mistakes. That's how we all learn!

Happy questing! 🗡️

---

*Made with ❤️ for beginners learning git and Python*
