#!/usr/bin/env python3
"""Create SemaLink GitHub Issues from backlog.csv using GitHub CLI.

Prerequisites:
  - gh auth login
  - repository created
  - labels and milestones created from the CSV files
  - GH_REPO=OWNER/sema-link

The script creates Issues and assigns their milestone. Add Issues to the
Project and connect child Issues to parent Epic Issues as sub-issues afterward.
"""
import csv, os, subprocess, sys

CSV_PATH = os.path.join(os.path.dirname(__file__), "backlog.csv")

AREA_MAP = {
    "Documentation": "devops", "Architecture": "devops", "Product": "devops",
    "Firmware": "firmware", "Protocol": "protocol", "Backend": "backend",
    "Simulator": "simulator", "Frontend": "frontend", "Security": "security",
    "QA": "qa", "DevOps": "devops"
}
SPRINT_MAP = {
    "Sprint 0": "Sprint 0 — Fundação",
    "Sprint 1": "Sprint 1 — Firmware",
    "Sprint 2": "Sprint 2 — Protocolo e Backend",
    "Sprint 3": "Sprint 3 — Simulador",
    "Sprint 4": "Sprint 4 — Plataforma",
    "Sprint 5": "Sprint 5 — Segurança e Integração",
    "Sprint 6": "Sprint 6 — Entrega MVP"
}

def run(args):
    return subprocess.check_output(args, text=True).strip()

def main():
    repo = os.environ.get("GH_REPO")
    if not repo:
        print("Defina GH_REPO=OWNER/sema-link", file=sys.stderr)
        sys.exit(2)
    with open(CSV_PATH, encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    for row in rows:
        body = f"""## Objetivo
{row['objective']}

## Critérios de aceitação
- [ ] {row['acceptance']}

## Planejamento
- **ID:** {row['id']}
- **Tipo:** {row['type']}
- **Épico:** {row['epic']}
- **Prioridade:** {row['priority']}
- **Sprint:** {row['sprint']}
- **Área:** {row['area']}
- **Status inicial:** {row['status']}

> Vincule esta Issue ao épico indicado como sub-issue e adicione-a ao Project.
"""
        labels = [
            "type: " + row["type"].lower(),
            "priority: " + row["priority"],
            "area: " + AREA_MAP.get(row["area"], "devops")
        ]
        cmd = ["gh", "issue", "create", "--repo", repo,
               "--title", row["title"], "--body", body,
               "--milestone", SPRINT_MAP[row["sprint"]]]
        for label in labels:
            cmd += ["--label", label]
        url = run(cmd)
        print(row["id"], url)
    print("\\nIssues criadas e milestones atribuídas.")
    print("Próximo: adicionar ao Project, configurar campos e vincular sub-issues.")

if __name__ == "__main__":
    main()
