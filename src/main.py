from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, StreamingResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import os
from contextlib import asynccontextmanager
from .camera import Camera, gen_frames

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Initialize camera on startup
    app.state.camera = Camera(source=0)
    yield
    # Cleanup on shutdown
    app.state.camera.stop()

app = FastAPI(title="PiCam Streamer", lifespan=lifespan)

# Setup templates and static files
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
templates = Jinja2Templates(directory=os.path.join(BASE_DIR, "templates"))
app.mount("/static", StaticFiles(directory=os.path.join(BASE_DIR, "static")), name="static")

@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    return templates.TemplateResponse(request, "index.html", {"title": "PiCam Live Feed"})

@app.get("/video_feed")
async def video_feed(request: Request):
    return StreamingResponse(
        gen_frames(request.app.state.camera), 
        media_type="multipart/x-mixed-replace; boundary=frame"
    )

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=9999)
