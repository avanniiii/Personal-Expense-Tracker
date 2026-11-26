# Git Merge Conflict – Record of Work

This file is a template to complete after performing the merge conflict practical.

## Conflict setup
- Branch 1: `feature/category-summary`
- Branch 2: `feature/monthly-summary`
- File edited in both branches: `README.md`
- Conflict area: the Features section

## What happened
Both branches changed the same section of the README. When the branches were merged, Git could not automatically decide which version to keep and reported a merge conflict.

## How I resolved it
1. Opened `README.md` and located the conflict markers (`<<<<<<<`, `=======`, `>>>>>>>`).
2. Combined the useful feature descriptions from both branches.
3. Removed all conflict markers and saved the file.
4. Ran the application and unit tests.
5. Added the resolved file and completed the merge commit.

## Reflection
Complete this section in your own words after taking screenshots of your actual branch changes, conflict, resolution and successful merge. Mention what caused the conflict and what you learned about collaboration using Git.
