#!/bin/bash

# SIPEKAR Run Script
# Menjalankan aplikasi

set -e

# Colors
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m'

# Activate venv if exists
if [ -d "venv" ]; then
    echo -e "${YELLOW}Activating virtual environment...${NC}"
    source venv/bin/activate
fi

echo -e "${GREEN}Starting SIPEKAR application...${NC}"
echo "Open your browser at: http://localhost:5000"
echo ""

python3 app.py
