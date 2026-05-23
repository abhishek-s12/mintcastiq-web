# MintCastIQ
MintCastIQ is a web‑first platform for resilient, audit‑grade trading card workflows.
It provides deterministic ingest pipelines, contributor‑safe tooling, and transparent provenance for every card scanned or submitted.

Originally prototyped as an Android app, MintCastIQ has evolved into a browser‑centric architecture with a mobile companion planned for future releases.

## 🚀 Vision
- MintCastIQ aims to bring forensic‑grade clarity to the trading card ecosystem.
- Build contributor‑safe, audit‑ready pipelines for card capture, validation, and provenance.
- Provide ergonomic tooling and documentation that empower contributors at every skill level.
- Maintain a modular, scalable architecture designed for community growth and future automation.
- Ensure every workflow is deterministic, reproducible, and transparent.

## 🧠 What MintCastIQ Solves
The trading card world is fragmented: inconsistent checklists, proprietary APIs, and non‑reproducible data pipelines.
**MintCastIQ provides:**
- A transparent ingest pipeline for checklists, scans, and metadata
- Deterministic hashing for deduplication and forensic validation
- Open, documented workflows that anyone can audit or extend
- A modular Django backend designed for long‑term maintainability

### 📂 Repository Structure
```Code
mintcastiq-web/
├── README.md                # Project overview and contributor landing page
├── CONTRIBUTING.md          # Collaboration and workflow guidelines
├── PRIVACY.md               # Data handling and contributor safety
├── DEVELOPMENT_GUIDE.md     # Environment setup, standards, and onboarding
├── docker-compose.yml       # Contributor-friendly Docker environment
├── backend/
│   └── mintcastiq/          # Django backend (no React/Node)
└──
```
...
**✨ Features**
- Full Django stack (no React/Node)
- PostgreSQL integration (external VFM instance)
- REST API powered by Django REST Framework
- Contributor‑friendly Docker setup
- Deterministic ingest and validation pipelines
- Audit‑grade hashing for every card (10 hashes per card)

**Modular architecture designed for future automation and mobile expansion**

🧩 [Getting Started](CONTRIBUTING.md)
1. Clone the repository
bash
git clone https://github.com/MintCastIQ/mintcastiq-web.git
cd mintcastiq-web
2. Create a Python virtual environment
bash
python3 -m venv venv
source venv/bin/activate
pip install --no-cache-dir -r requirements.txt
3. Configure environment variables
bash
cp .env.example .env
# Fill in DB credentials and service configuration
4. Run with Docker
bash
docker compose up -d
5. Run the Django server (local dev)
bash
python manage.py migrate
python manage.py runserver
🧭 Architecture Overview
MintCastIQ is built around deterministic, audit‑grade pipelines:

Ingest Layer  
Parses raw vendor checklists (Topps, Panini, etc.) into normalized structures.

Validation Layer  
Ensures schema correctness, provenance, and contributor‑safe transformations.

Hashing Layer  
Generates 10 forensic hashes per card for deduplication and long‑term integrity.

Storage Layer  
Persists normalized data into PostgreSQL (VFM instance).

API Layer  
Exposes REST endpoints for UI, automation, and future mobile clients.

🧱 Principles
Audit‑grade clarity — every workflow is documented, reproducible, and contributor‑safe.

No secrets in commits — contributors must avoid committing personal data or credentials.

Modularity — infrastructure, ingest pipelines, and services are designed for scale and adaptability.

Determinism — ingest and validation workflows avoid destructive operations and preserve provenance.

Contributor safety — documentation, tooling, and workflows are designed to protect contributors from accidental data exposure.

🤝 Contributing
MintCastIQ thrives on collaboration.

Read CONTRIBUTING.md before submitting pull requests.

Check out good first issues and help wanted labels.

Follow the deterministic workflow guidelines in DEVELOPMENT_GUIDE.md.

Participate in discussions to help shape the roadmap and contributor experience.

If you're new to the project, start with the pinned issue:
📌 “Start Here: How to Contribute to MintCastIQ”

🗺️ Roadmap (High‑Level)
Q2: Checklist ingest stabilization + contributor onboarding improvements

Q3: Web UI for card scanning + mobile companion prototype

Q4: Community dataset ingestion + advanced provenance tooling

Future: Automated grading benchmarks, ML‑assisted validation, and contributor reputation system

📜 License
The project will be released under an open‑source license (to be finalized).
All contributions are reviewed for audit clarity and contributor safety.
