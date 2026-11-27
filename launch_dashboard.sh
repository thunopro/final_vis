#!/usr/bin/env bash
# launch_dashboard.sh
# Starts a local web server to view the interactive research dashboard.
cd "$(dirname "$0")"
PORT=8088
echo "=========================================================="
echo "Starting Research Dashboard on http://localhost:$PORT/dashboard/"
echo "Press Ctrl+C to terminate the server when finished."
echo "=========================================================="
python3 -m http.server $PORT
