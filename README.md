# 📸 PiCam Streamer

A simple yet robust web server for Raspberry Pi to stream live video from a USB camera. Designed for remote monitoring over Tailscale.

## ✨ Features
- **Live Streaming**: Low-latency MJPEG video feed.
- **FastAPI Backend**: Modern, asynchronous, and efficient.
- **Responsive UI**: Works on desktop and mobile browsers.
- **Tailscale Optimized**: Accessible globally on your private network.

## 🚀 Quick Setup (on Raspberry Pi)

1. **Clone the repository**:
   ```bash
   git clone <repo-url>
   cd PiCam
   ```

2. **Run the setup script**:
   ```bash
   chmod +x setup_pi.sh
   ./setup_pi.sh
   ```

3. **Start the server**:
   ```bash
   sudo systemctl start picam
   ```

## 🌐 Accessing the Feed

### Local Access
Open your browser and navigate to:
`http://<pi-local-ip>:9999`

### Tailscale Access
If you have Tailscale installed on your Pi and your accessing device:
`http://<pi-tailscale-ip>:9999`
*Alternatively, use the Tailscale hostname: `http://raspi:9999`*

## 🛠 Troubleshooting
- **No Camera Found**: Ensure your USB camera is connected. Check with `ls /dev/video*`.
- **Feed not Loading**: Verify OpenCV is correctly installed. `setup_pi.sh` handles this, but you may need to check logs: `sudo journalctl -u picam -f`.
- **Port Conflict**: If port 9999 is taken, modify `src/main.py` and the `picam.service` file.

## 📦 Tech Stack
- **Back-end**: Python, FastAPI, Uvicorn, OpenCV.
- **Front-end**: HTML5, CSS3, Vanilla JS.
- **DevOps**: Systemd for persistence.

---
*Created by Gemini CLI*
