#!/bin/bash

# SIPEKAR Setup Script
# Memudahkan setup dan running aplikasi

set -e

echo "=========================================="
echo "SIPEKAR - Setup Script"
echo "=========================================="

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Check Python
echo -e "${YELLOW}[1/4] Checking Python installation...${NC}"
if ! command -v python3 &> /dev/null; then
    echo -e "${RED}Python 3 is not installed. Please install Python 3.10+${NC}"
    exit 1
fi

PYTHON_VERSION=$(python3 --version | cut -d' ' -f2)
echo -e "${GREEN}✓ Python $PYTHON_VERSION found${NC}"

# Create virtual environment (optional)
echo -e "${YELLOW}[2/4] Setting up dependencies...${NC}"
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
    source venv/bin/activate
fi

# Install requirements
pip install -r requirements.txt
echo -e "${GREEN}✓ Dependencies installed${NC}"

# Initialize database
echo -e "${YELLOW}[3/4] Initializing database...${NC}"
python3 << EOF
import sys
sys.path.insert(0, '.')
from app import create_app, db
from app.models import Consultation, Rule, Question

app = create_app()
with app.app_context():
    db.create_all()
    print("✓ Database initialized")
EOF

# Create .env if not exists
echo -e "${YELLOW}[4/4] Configuring environment...${NC}"
if [ ! -f ".env" ]; then
    cp .env .env.backup || true
    cat > .env << EOF
FLASK_APP=app.py
FLASK_ENV=development
SECRET_KEY=sipekar-secret-key-2026
DATABASE_URL=sqlite:///sipekar.db
EOF
    echo "✓ .env file created"
else
    echo "✓ .env file already exists"
fi

echo ""
echo -e "${GREEN}=========================================="
echo "Setup completed successfully!"
echo "=========================================${NC}"
echo ""
echo "To start the application, run:"
echo -e "  ${YELLOW}python3 app.py${NC}"
echo ""
echo "Then open your browser at:"
echo -e "  ${YELLOW}http://localhost:5000${NC}"
echo ""
