#!/bin/bash
# PiCam Setup Script for Raspberry Pi OS

# Color output
GREEN='\033[0;32m'
NC='\033[0m' # No Color

echo -e "${GREEN}🚀 Starting PiCam Setup...${NC}"

# Update system packages
sudo apt-get update
sudo apt-get install -y \
    python3-pip \
    python3-venv \
    libopencv-dev \
    python3-opencv \
    libgl1-mesa-glx

# Create virtual environment
echo -e "${GREEN}📦 Creating virtual environment...${NC}"
python3 -m venv venv
source venv/bin/activate

# Install dependencies
echo -e "${GREEN}📚 Installing Python dependencies...${NC}"
pip install --upgrade pip
pip install -r requirements.txt

# Setup Systemd Service (Optional but recommended)
SERVICE_FILE="/etc/systemd/system/picam.service"
WORKING_DIR=$(pwd)
USERNAME=$(whoami)

echo -e "${GREEN}⚙️ Creating systemd service...${NC}"
sudo bash -c "cat > $SERVICE_FILE" <<EOF
[Unit]
Description=PiCam Streamer Web Server
After=network.target

[Service]
User=$USERNAME
WorkingDirectory=$WORKING_DIR
ExecStart=$WORKING_DIR/venv/bin/uvicorn src.main:app --host 0.0.0.0 --port 9999
Restart=always

[Install]
WantedBy=multi-user.target
EOF

sudo systemctl daemon-reload
sudo systemctl enable picam

echo -e "${GREEN}✅ Setup Complete!${NC}"
echo -e "Start the server manually with: ${GREEN}source venv/bin/activate && uvicorn src.main:app --host 0.0.0.0 --port 9999${NC}"
echo -e "Or use the service: ${GREEN}sudo systemctl start picam${NC}"
