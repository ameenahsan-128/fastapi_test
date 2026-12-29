# Git Solutions & Examples

Reference solutions for Git challenges.

## Solution 01: Repository Setup

```bash
# Initialize repository
mkdir my-project
cd my-project
git init

# Configure Git
git config user.name "John Doe"
git config user.email "john@example.com"

# Create .gitignore
cat > .gitignore << EOF
node_modules/
.env
*.log
.DS_Store
__pycache__/
*.pyc
EOF

# Create README
echo "# My Project" > README.md
echo "Description of my project" >> README.md

# First commit
git add .
git commit -m "Initial commit: Add README and .gitignore"

# Verify
git log --oneline
git status
```

---

## Solution 02: Branching Workflow

```bash
# Create and switch to feature branch
git checkout -b feature/add-login

# Make changes
echo "Login functionality" > login.js
git add login.js
git commit -m "Add login functionality"

# Switch back to main
git checkout main

# Merge feature branch
git merge feature/add-login

# Delete feature branch
git branch -d feature/add-login

# View branches
git branch -a
```

---

## Solution 03: Handling Merge Conflicts

```bash
# Scenario: Two branches modify same file

# Branch A
git checkout -b branch-a
echo "Feature A" > feature.txt
git add feature.txt
git commit -m "Add feature A"

# Branch B
git checkout main
git checkout -b branch-b
echo "Feature B" > feature.txt
git add feature.txt
git commit -m "Add feature B"

# Merge A into main (success)
git checkout main
git merge branch-a

# Merge B into main (conflict!)
git merge branch-b

# Resolve conflict:
# 1. Open feature.txt
# 2. Edit to resolve conflict markers
# 3. Save file

# Complete merge
git add feature.txt
git commit -m "Merge branch-b: Resolve conflict in feature.txt"

# Clean up
git branch -d branch-a branch-b
```

---

## Solution 04: Remote Repository

```bash
# Add remote
git remote add origin https://github.com/username/repo.git

# Verify remote
git remote -v

# Push to remote
git push -u origin main

# Clone repository
git clone https://github.com/username/repo.git
cd repo

# Pull latest changes
git pull origin main

# Push changes
git add .
git commit -m "Update files"
git push origin main
```

---

## Solution 05: Stashing Changes

```bash
# Make changes
echo "Work in progress" > wip.txt

# Stash changes
git stash save "WIP: New feature"

# View stashes
git stash list

# Switch branches
git checkout other-branch

# Return and apply stash
git checkout main
git stash apply

# Or apply and remove from stash
git stash pop

# Drop specific stash
git stash drop stash@{0}

# Clear all stashes
git stash clear
```

---

## Solution 06: Interactive Rebase

```bash
# Create multiple commits
echo "Line 1" > file.txt
git add file.txt
git commit -m "Add line 1"

echo "Line 2" >> file.txt
git add file.txt
git commit -m "Add line 2"

echo "Line 3" >> file.txt
git add file.txt
git commit -m "Add line 3"

# Interactive rebase (last 3 commits)
git rebase -i HEAD~3

# In editor, change 'pick' to 'squash' for commits to combine
# Save and exit

# Edit commit message
# Save and exit

# View result
git log --oneline
```

---

## Solution 07: Cherry-pick

```bash
# Scenario: Pick specific commit from another branch

# Create feature branch with commits
git checkout -b feature
echo "Feature 1" > f1.txt
git add f1.txt
git commit -m "Feature 1"

echo "Feature 2" > f2.txt
git add f2.txt
git commit -m "Feature 2"

echo "Feature 3" > f3.txt
git add f3.txt
git commit -m "Feature 3"

# Get commit hash for Feature 2
COMMIT_HASH=$(git log --oneline | grep "Feature 2" | cut -d' ' -f1)

# Switch to main and cherry-pick
git checkout main
git cherry-pick $COMMIT_HASH

# Verify
git log --oneline
ls -la  # Should see f2.txt but not f1.txt or f3.txt
```

---

## Best Practices

### Commit Messages
```bash
# Good commit messages
git commit -m "Add user authentication with JWT"
git commit -m "Fix: Resolve memory leak in data processing"
git commit -m "Refactor: Extract validation logic to separate module"

# Bad commit messages (avoid these)
git commit -m "fix"
git commit -m "updates"
git commit -m "asdf"
```

### Branch Naming
```bash
# Good branch names
git checkout -b feature/user-authentication
git checkout -b bugfix/login-error
git checkout -b hotfix/security-patch
git checkout -b refactor/database-layer

# Bad branch names (avoid these)
git checkout -b test
git checkout -b new-stuff
git checkout -b branch1
```

### Workflow Example
```bash
# 1. Start from updated main
git checkout main
git pull

# 2. Create feature branch
git checkout -b feature/new-dashboard

# 3. Make changes and commit frequently
git add components/Dashboard.js
git commit -m "Add Dashboard component structure"

git add components/Dashboard.css
git commit -m "Add Dashboard styling"

git add api/dashboard.js
git commit -m "Add Dashboard API integration"

# 4. Push to remote
git push -u origin feature/new-dashboard

# 5. Create pull request on GitHub

# 6. After approval, merge and cleanup
git checkout main
git pull
git branch -d feature/new-dashboard
```

---

## Common Issues & Solutions

### Undo Last Commit (Keep Changes)
```bash
git reset --soft HEAD~1
```

### Undo Last Commit (Discard Changes)
```bash
git reset --hard HEAD~1
```

### Change Last Commit Message
```bash
git commit --amend -m "New commit message"
```

### Unstage File
```bash
git reset HEAD <file>
```

### Discard Local Changes
```bash
git checkout -- <file>
```

### View Differences
```bash
git diff                    # Unstaged changes
git diff --staged          # Staged changes
git diff main..feature     # Between branches
```
