#!/usr/bin/env bash
# Starts the app's own server on this runner with an empty database and a fake mail provider.
# Usage: bash scripts/isolated/start_server.sh <server dir> <private log dir>
# No live key exists here. All output goes to the log dir, which is encrypted before upload.
set -euo pipefail
DIR=$1; mkdir -p "$2"; LOGS=$(cd "$2" && pwd); HERE=$(cd "$(dirname "$0")" && pwd)
sudo systemctl start postgresql
for _ in $(seq 1 30); do sudo -u postgres pg_isready -q && break; sleep 1; done
sudo -u postgres psql -qc "CREATE USER tester WITH PASSWORD 'tester' SUPERUSER" >/dev/null 2>&1 || true
sudo -u postgres createdb -O tester awenova_test >/dev/null 2>&1 || true
export DATABASE_URL="postgresql://tester:tester@127.0.0.1:5432/awenova_test"
export NEXT_PUBLIC_APP_URL="http://10.0.2.2:3000" NEXT_TELEMETRY_DISABLED=1
export RESEND_BASE_URL="http://127.0.0.1:4010" RESEND_API_KEY="re_local_test_only" EMAIL_FROM="AweNova <test@example.com>"
SESSION_SECRET=$(openssl rand -hex 32); CYCLE_ENCRYPTION_KEY=$(openssl rand -hex 32); export SESSION_SECRET CYCLE_ENCRYPTION_KEY
nohup setsid python3 "$HERE/mail.py" "$LOGS/mail/inbox.txt" >"$LOGS/mail.log" 2>&1 &
cd "$DIR"
npx prisma db push --skip-generate >"$LOGS/db.log" 2>&1 || { echo "::error::database setup failed: see the encrypted log"; exit 1; }
nohup setsid npx next start -H 0.0.0.0 -p 3000 >"$LOGS/server.log" 2>&1 &
for _ in $(seq 1 60); do curl -fs -o /dev/null http://127.0.0.1:3000/api/health && { echo "Server is up"; exit 0; }; sleep 2; done
echo "::error::server did not start: see the encrypted log"; exit 1
