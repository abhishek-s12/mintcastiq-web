# Contributing to MintCastIQ
MintCastIQ welcomes contributors who value clarity, reproducibility, and audit‑grade workflows.
This document explains how to contribute, how to open issues, and how to submit PRs.
For development setup, coding standards, and best practices, see [here](DEVELOPMENT_GUIDE.md)
## 🧭 Contribution Workflow
### 1. Fork or clone the repository
External contributors: fork the repo
Collaborators: clone directly
```bash
git clone https://github.com/MintCastIQ/mintcastiq-web.git
cd mintcastiq-web
```
### 2. Create a feature branch from develop
All work must branch from develop, not main.
```bash
git checkout develop
git pull
git checkout -b feature/<short-descriptor>
```
#### **Branch naming rules:**
- short
- descriptive
- purpose\‑specific
#### **Examples:**
- feature/otp-service
- bugfix/session-migration
- docs/ingest-overview
### 3. Make focused, isolated changes
- One logical unit per branch
- Keep scope tight
- Avoid mixing unrelated changes
**If your work touches multiple systems, open an Issue first to confirm alignment.**
### 4. Run tests before committing
All changes must pass the test suite.
```bash
pytest
```
### 5. Commit with clear, contributor‑safe messages
Use conventional commits:
```bash
git commit -m "feat: implement OTP hashing service"
git commit -m "fix: correct ingest normalization for Panini"
git commit -m "docs: update ingest pipeline notes"
```
Avoid:
- ambiguous messages
- personal data
- references to private systems
### 6. Push and open a Pull Request
```bash
git push -u origin feature/<short-descriptor>
```
#### Open a PR against develop.

##### 📦 Pull Request Expectations
**Every PR must include:**
- Summary — what changed
- Reasoning — why this change exists
- Testing notes — what you validated
- Screenshots (if UI‑related)
- Migration notes (if schema changes occurred)
**PRs are reviewed for:**
- clarity
- reproducibility
- contributor safety
- architectural alignment
**Expect feedback** — MintCastIQ is a forensic‑grade project, not a “just merge it” repo.
## 🧩 Issues & Discussions
### Open an Issue when:
- proposing a new feature
- reporting a bug
- requesting clarification
- planning a multi‑module change
### Issues should include:
- context
- expected behavior
- reproduction steps (if applicable)
- proposed approach (optional but helpful)
### Use Discussions for:
- design questions
- roadmap alignment
- architectural proposals
- contributor onboarding questions
## 👥 Contributor Roles
### External Contributors
- Work from forks
- Open PRs to develop
- May open Issues
- Cannot self‑assign Issues
### Collaborators
- Added by maintainers
- Can push branches directly
- Can self‑assign Issues
- Must still follow PR workflow
### Maintainers
- Review and merge PRs
- Enforce audit‑grade clarity
- Maintain roadmap alignment
- Ensure contributor safety
- Manage documentation quality

## 🧹 Git Hygiene
Never commit:
- secrets
- credentials
- personal data
- API keys
- real card images or metadata
Ignore generated/local files
```Code
node_modules/
logs/
webvenv/
__pycache__/
```
Tag milestones clearly
```bash
git tag -a v0.1.0 -m "Initial migration"
git push origin v0.1.0
```
## 🔒 Contributor Safety
MintCastIQ is designed to be contributor‑safe and privacy‑respecting.
You must:
- avoid committing personal data
- avoid committing secrets
- use environment variables for sensitive configuration
- follow the guidelines in PRIVACY.md

## 📎 Linked Documents
To keep this file focused, all development‑related topics live elsewhere.

[DEVELOPMENT_GUIDE](DEVELOPMENT_GUIDE.md) — local setup, environment, best practices, coding standards.
[PRIVACY](PRIVACY.md) — contributor safety, data handling rules.
[README](README.md) — project overview, architecture, vision.
[ROADMAP](ROADMAP.md) (optional) — long‑term direction.

## 🤝 Community Standards
- Communicate clearly and respectfully
- Document architectural decisions
- Follow project branding and ergonomic guidelines
- Help maintain a welcoming, contributor‑safe environment
