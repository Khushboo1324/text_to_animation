"""Pydantic schema definitions for structured animation representations."""

from typing import List, Literal, Optional, Tuple
from pydantic import BaseModel, Field


class AnimationObject(BaseModel):
    """Represents a Manim object (shape, text, etc.)."""
    
    type: Literal["circle", "square", "rectangle", "text", "arrow"]
    color: str = "white"
    position: Tuple[float, float, float] = (0, 0, 0)
    scale: float = 1.0
    text_content: Optional[str] = None  # for text objects


class Animation(BaseModel):
    """Represents an animation action."""
    
    type: Literal["move", "scale", "rotate", "fade_in", "fade_out", "color_change", "write"]
    target: str  # reference to object type
    duration: float = 1.0
    
    # Optional parameters depending on animation type
    end_position: Optional[Tuple[float, float, float]] = None
    scale_factor: Optional[float] = None
    angle: Optional[float] = None
    color: Optional[str] = None


class AnimationScene(BaseModel):
    """Complete animation scene specification."""
    
    objects: List[AnimationObject] = Field(default_factory=list)
    animations: List[Animation] = Field(default_factory=list)
    duration: Optional[float] = None
    background_color: str = "black"
