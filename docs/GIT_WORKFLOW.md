# MintCastIQ Git Workflow (Solo Developer, Local‑Feature Edition)
A deterministic, low‑noise branching strategy optimized for a single developer with local‑only feature branches.

1. Branch Roles
    - main
        - Always stable
        - Always deployable
        - Only updated via PRs on GitHub
        - Contains merge commits from develop
    - develop
        - Temporary integration branch
        - Only pushed when ready for a PR
        - Recreated fresh from main after each PR
    - feature/\* (LOCAL ONLY)
        - Never pushed to origin
        - Short‑lived
        - Created from develop
        - Merged into develop locally
        - Deleted immediately after merging
2. Standard Workflow
             

    - **Step 1** — Start fresh from main
              
         ```Code
         git checkout main
         git pull
         ``` 
    - **Step 2** — Recreate develop (if needed)
                - If develop does not exist:

              ```Code
              git checkout -b develop
              git push -u origin develop
              ```
              - If it does exist:

          Code
          git checkout develop
          git pull
Step 3 — Create a LOCAL feature branch
Code
git checkout develop
git checkout -b feature/my_feature
✔ You do NOT push this branch
✔ It exists only on your machine
✔ It is disposable
Step 4 — Work locally
Commit as needed:

Code
git add .
git commit -m "Implement XYZ"
You do not push.

Step 5 — Merge feature → develop (local only)
Code
git checkout develop
git merge feature/my_feature
Step 6 — Delete the feature branch (local only)
Code
git branch -d feature/my_feature
Step 7 — Push develop to origin
Only when you are ready for a PR:

Code
git push
Step 8 — Open PR: develop → main
On GitHub:

Create PR from develop into main

Merge using normal merge commit (not squash, not rebase)

This creates a merge commit on main.

Step 9 — Sync local main
Code
git checkout main
git pull
Step 10 — Delete develop (local + remote)
Local:

Code
git branch -d develop
Remote:

Code
git push origin --delete develop
Step 11 — Recreate develop from main
Code
git checkout main
git pull
git checkout -b develop
git push -u origin develop
Now you’re ready for the next feature.

3. Why commit hashes differ (and why it’s OK)
When GitHub merges develop → main using a merge commit:

main gets a new merge commit

develop stays at the last real commit

content is identical

commit hashes differ

This is normal and expected.

4. Rules of Thumb
✔ Feature branches are local only
✔ Never push feature branches
✔ Always merge feature → develop locally
✔ Only push develop when ready for PR
✔ Always merge develop → main via PR
✔ Always delete develop after PR
✔ Always recreate develop from main
✔ Never squash PRs
✔ Never rebase main or develop
5. Visual Summary
Code
main
  ↑
  │  (PR merge commit)
  │
develop  ← merge feature (local)
   ↑
   │
feature/* (local only)
After PR:

Code
main (ahead by merge commit)
develop (deleted)
feature/* (deleted)
Then:

Code
develop ← recreated from main
