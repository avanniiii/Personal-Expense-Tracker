# Merge Conflict Resolution Log

## Project: Personal Expense Tracker

### Objective

To demonstrate Git branching, merging and manual conflict resolution using a Python-based expense tracking application.

### Execution Record

| Step | Command | Result |
|---|---|---|
| 1 | `git init` | Initialized local repository |
| 2 | `git add .` and `git commit` | Initial commit created: `1e0e740` |
| 3 | `git switch -c feature/category-summary` | Created first feature branch |
| 4 | `git switch main` and `git switch -c feature/monthly-summary` | Created second feature branch |
| 5 | `git pull origin main` | Successfully performed fast-forward update |
| 6 | `git merge --no-ff feature/category-summary` | Successful merge: `e256122` |
| 7 | `git merge feature/monthly-summary` | Merge conflict detected in README.md |
| 8 | `git status` and `git diff` | Identified conflicting documentation |
| 9 | Manual editing | Combined both feature descriptions and removed conflict markers |
| 10 | `git add README.md` | Marked conflict as resolved |
| 11 | `python3 -m unittest -v` | All six unit tests passed |
| 12 | `git commit` | Resolution commit created: `03ae7fd` |
| 13 | `git push origin main` | Final merged project uploaded to GitHub |
| 14 | `git status` | Working tree clean |

### Cause of Conflict

Both feature branches modified overlapping lines in the Features section of README.md. Git could not automatically combine these changes and therefore reported a merge conflict.

### Final Resolved Features

- Add an expense with date, category, amount and description
- View all saved expenses
- Calculate the overall expense total
- View total expenses grouped by category
- View monthly spending reports for a selected month

### Testing Results

All six automated unit tests passed after resolving the merge conflict.

### Reflection

This practical demonstrated how Git enables independent development through branching. I learned to identify conflicting changes using Git commands, manually combine useful modifications, and verify the project before committing and pushing the final resolution.