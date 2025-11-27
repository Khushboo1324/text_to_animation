"""FastAPI server for text-to-animation generation."""

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel
from pathlib import Path
from typing import Optional

from .slm_schema import AnimationScene
from .generator import ManimCodeGenerator
from .render import ManimRenderer


app = FastAPI(
    title="Text to Animation API",
    description="Generate animations from structured specifications",
    version="0.1.0"
)

# Initialize components
generator = ManimCodeGenerator()
renderer = ManimRenderer()


class GenerateRequest(BaseModel):
    """Request model for animation generation."""
    scene: AnimationScene
    quality: str = "medium"
    render: bool = True


class GenerateResponse(BaseModel):
    """Response model for animation generation."""
    code: str
    video_path: Optional[str] = None


@app.get("/")
async def root():
    """Health check endpoint."""
    return {
        "status": "ok",
        "message": "Text to Animation API is running"
    }


@app.post("/generate", response_model=GenerateResponse)
async def generate_animation(request: GenerateRequest):
    """
    Generate Manim code and optionally render animation.
    
    Args:
        request: Generation request with scene specification
    
    Returns:
        Generated code and optional video path
    """
    
    try:
        # Generate Manim code
        code = generator.generate(request.scene)
        
        response = GenerateResponse(code=code)
        
        # Optionally render
        if request.render:
            video_path = renderer.render(
                code,
                quality=request.quality
            )
            
            if video_path:
                response.video_path = str(video_path)
        
        return response
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/video/{video_name}")
async def get_video(video_name: str):
    """Serve rendered video files."""
    
    video_path = Path("media") / video_name
    
    if not video_path.exists():
        raise HTTPException(status_code=404, detail="Video not found")
    
    return FileResponse(video_path, media_type="video/mp4")


@app.get("/health")
async def health_check():
    """Detailed health check."""
    return {
        "status": "healthy",
        "components": {
            "generator": "ok",
            "renderer": "ok"
        }
    }
