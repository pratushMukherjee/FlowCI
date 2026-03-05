#!/usr/bin/env bash
set -euo pipefail

BASE_URL="${1:-http://localhost:8000}"

echo "=== Seeding FlowCI ==="

# Create pipelines
echo "[1/3] Creating pipelines..."

P1=$(curl -s -X POST "$BASE_URL/api/v1/pipelines" \
  -H "Content-Type: application/json" \
  -d '{"name":"auth-service","language":"python","repo_url":"https://github.com/example/auth","branch":"main","steps":[{"name":"Install","command":"pip install -r requirements.txt","order":0},{"name":"Lint","command":"ruff check .","order":1},{"name":"Test","command":"pytest -v","order":2},{"name":"Build","command":"docker build -t auth .","order":3}]}')
P1_ID=$(echo "$P1" | python -c "import sys,json; print(json.load(sys.stdin)['id'])")
echo "  Created: auth-service ($P1_ID)"

P2=$(curl -s -X POST "$BASE_URL/api/v1/pipelines" \
  -H "Content-Type: application/json" \
  -d '{"name":"web-frontend","language":"node","repo_url":"https://github.com/example/web","branch":"develop","steps":[{"name":"Install","command":"npm ci","order":0},{"name":"Lint","command":"npm run lint","order":1},{"name":"Test","command":"npm test","order":2},{"name":"Build","command":"npm run build","order":3},{"name":"E2E","command":"npx cypress run","order":4}]}')
P2_ID=$(echo "$P2" | python -c "import sys,json; print(json.load(sys.stdin)['id'])")
echo "  Created: web-frontend ($P2_ID)"

P3=$(curl -s -X POST "$BASE_URL/api/v1/pipelines" \
  -H "Content-Type: application/json" \
  -d '{"name":"api-gateway","language":"go","repo_url":"https://github.com/example/gateway","branch":"main","steps":[{"name":"Build","command":"go build ./...","order":0},{"name":"Test","command":"go test ./...","order":1}]}')
P3_ID=$(echo "$P3" | python -c "import sys,json; print(json.load(sys.stdin)['id'])")
echo "  Created: api-gateway ($P3_ID)"

# Trigger runs
echo "[2/3] Triggering build runs..."
for PID in "$P1_ID" "$P2_ID" "$P3_ID"; do
  curl -s -X POST "$BASE_URL/api/v1/pipelines/$PID/runs" > /dev/null
  curl -s -X POST "$BASE_URL/api/v1/pipelines/$PID/runs" > /dev/null
done
echo "  Triggered 6 runs"

# Verify
echo "[3/3] Verifying..."
TOTAL=$(curl -s "$BASE_URL/api/v1/pipelines" | python -c "import sys,json; print(json.load(sys.stdin)['total'])")
echo "  Pipelines: $TOTAL"
echo ""
echo "Seed complete! Visit http://localhost:3000"
