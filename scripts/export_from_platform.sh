#!/usr/bin/env bash
#
# export_from_platform.sh
# ------------------------------------------------------------
# Erstellt/aktualisiert eine saubere, GitHub-taugliche Kopie des
# Projekts aus der Abacus.AI-Plattform-Umgebung heraus.
#
# Verwendung (in der Plattform-Umgebung):
#   bash scripts/export_from_platform.sh /pfad/zum/zielordner
#
# Danach im Zielordner:
#   git add . && git commit -m "Update" && git push
# ------------------------------------------------------------
set -euo pipefail

SRC_APP="/home/ubuntu/agentic_product_management/nextjs_space"
SRC_AGENTS="/home/ubuntu/shared"
SRC_REPORTS="/home/ubuntu/reports"

DEST="${1:-/home/ubuntu/agentic_pm_github_export}"

echo "Exportiere nach: $DEST"
mkdir -p "$DEST/nextjs_space" "$DEST/agents" "$DEST/docs/playbooks" "$DEST/docs/reports"

# App-Code (ohne Ballast & Secrets)
rsync -a --delete \
  --exclude=node_modules \
  --exclude=.next \
  --exclude=.build \
  --exclude=out \
  --exclude=dist \
  --exclude=.env \
  --exclude=.env.local \
  --exclude=.deploy \
  --exclude='*.log' \
  --exclude='*.tsbuildinfo' \
  --exclude=.DS_Store \
  "$SRC_APP/" "$DEST/nextjs_space/"

# yarn.lock als echte Datei (nicht als Symlink) auflösen
rm -f "$DEST/nextjs_space/yarn.lock"
cp -L "$SRC_APP/yarn.lock" "$DEST/nextjs_space/yarn.lock"

# Agenten
cp "$SRC_AGENTS"/*.py "$DEST/agents/"

# Dokumente (nur Markdown)
cp "$SRC_REPORTS"/agentic_pm_playbooks/*.md "$DEST/docs/playbooks/"
find "$SRC_REPORTS" -maxdepth 1 -name '*.md' -exec cp {} "$DEST/docs/reports/" \;

echo "Fertig. Nicht vergessen: .env NIEMALS committen."
