# Git Practice & Study Guide

Learn Git version control fundamentals and workflows.

## Challenges

### Level 1: Git Basics (15 min each)

1. **Repository Setup**
   - Initialize a new repository
   - Configure user name and email
   - Create .gitignore file
   - Make first commit

2. **Basic Operations**
   - Stage files (git add)
   - Commit changes (git commit)
   - View history (git log)
   - Check status (git status)

3. **Branching Basics**
   - Create new branch
   - Switch between branches
   - List all branches
   - Delete a branch

---

### Level 2: Collaboration (20 min each)

4. **Remote Repositories**
   - Add remote origin
   - Push to remote
   - Pull from remote
   - Clone repository

5. **Merge & Conflicts**
   - Merge branches
   - Resolve merge conflicts
   - Use merge tools
   - Abort merge

6. **Stashing**
   - Stash changes
   - Apply stash
   - List stashes
   - Drop stash

---

### Level 3: Advanced (30 min each)

7. **Rebasing**
   - Interactive rebase
   - Rebase vs merge
   - Squash commits
   - Reorder commits

8. **Cherry-picking**
   - Pick specific commits
   - Apply to different branch
   - Handle conflicts

9. **Git Workflows**
   - Feature branch workflow
   - Gitflow workflow
   - Pull request process

---

## Quick Start

```bash
cd frontend/git/challenges

# Challenge 01: Initialize repo
mkdir my-project
cd my-project
git init
git config user.name "Your Name"
git config user.email "your.email@example.com"

# Create first file
echo "# My Project" > README.md
git add README.md
git commit -m "Initial commit"

# View history
git log --oneline
```

---

## Common Commands Cheatsheet

### Basic Commands
```bash
git init                    # Initialize repository
git status                  # Check status
git add <file>             # Stage file
git add .                  # Stage all files
git commit -m "message"    # Commit changes
git log                    # View history
git log --oneline          # Compact history
```

### Branching
```bash
git branch                 # List branches
git branch <name>          # Create branch
git checkout <name>        # Switch branch
git checkout -b <name>     # Create and switch
git merge <branch>         # Merge branch
git branch -d <name>       # Delete branch
```

### Remote Operations
```bash
git remote add origin <url>  # Add remote
git push -u origin main      # Push to remote
git pull                     # Pull from remote
git clone <url>              # Clone repository
git fetch                    # Fetch changes
```

### Undoing Changes
```bash
git reset HEAD <file>      # Unstage file
git checkout -- <file>     # Discard changes
git revert <commit>        # Revert commit
git reset --hard <commit>  # Reset to commit
```

### Stashing
```bash
git stash                  # Stash changes
git stash list             # List stashes
git stash apply            # Apply stash
git stash pop              # Apply and drop
git stash drop             # Delete stash
```

---

## Practice Scenarios

### Scenario 1: Feature Development
```bash
# Create feature branch
git checkout -b feature/user-auth

# Make changes
# ... edit files ...

# Commit changes
git add .
git commit -m "Add user authentication"

# Switch to main and merge
git checkout main
git merge feature/user-auth

# Delete feature branch
git branch -d feature/user-auth
```

### Scenario 2: Fixing Conflicts
```bash
# Create conflicting changes
git checkout -b branch-a
echo "Version A" > file.txt
git add file.txt
git commit -m "Version A"

git checkout main
git checkout -b branch-b
echo "Version B" > file.txt
git add file.txt
git commit -m "Version B"

# Merge and resolve conflict
git checkout main
git merge branch-a  # Success
git merge branch-b  # Conflict!

# Resolve manually, then:
git add file.txt
git commit -m "Resolve conflict"
```

### Scenario 3: Collaborative Workflow
```bash
# Clone repository
git clone https://github.com/user/repo.git
cd repo

# Create feature branch
git checkout -b feature/new-feature

# Make changes and commit
git add .
git commit -m "Add new feature"

# Push to remote
git push -u origin feature/new-feature

# Create pull request on GitHub
# After review and approval, merge on GitHub

# Update local main
git checkout main
git pull
```

---

## Resources

- **Official Git Book**: https://git-scm.com/book/en/v2
- **Interactive Tutorial**: https://learngitbranching.js.org/
- **Git Cheatsheet**: https://education.github.com/git-cheat-sheet-education.pdf
- **Visualizing Git**: https://git-school.github.io/visualizing-git/

---

## Tips

1. **Commit Often**: Small, focused commits are better
2. **Write Good Messages**: Describe what and why, not how
3. **Use Branches**: Keep main/master clean
4. **Pull Before Push**: Avoid conflicts
5. **Review Before Commit**: Check `git diff` and `git status`
