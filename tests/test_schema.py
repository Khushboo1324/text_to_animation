"""Tests for schema definitions."""

import pytest
from pydantic import ValidationError

from src.slm_schema import AnimationObject, Animation, AnimationScene


def test_animation_object_creation():
    """Test creating a valid AnimationObject."""
    obj = AnimationObject(
        type="circle",
        color="blue",
        position=(1.0, 2.0, 0.0),
        scale=1.5
    )
    
    assert obj.type == "circle"
    assert obj.color == "blue"
    assert obj.position == (1.0, 2.0, 0.0)
    assert obj.scale == 1.5


def test_animation_object_defaults():
    """Test AnimationObject with default values."""
    obj = AnimationObject(type="square")
    
    assert obj.color == "white"
    assert obj.position == (0, 0, 0)
    assert obj.scale == 1.0


def test_animation_creation():
    """Test creating a valid Animation."""
    anim = Animation(
        type="move",
        target="circle",
        duration=2.0,
        end_position=(3.0, 0.0, 0.0)
    )
    
    assert anim.type == "move"
    assert anim.target == "circle"
    assert anim.duration == 2.0
    assert anim.end_position == (3.0, 0.0, 0.0)


def test_animation_scene_creation():
    """Test creating a complete AnimationScene."""
    scene = AnimationScene(
        objects=[
            AnimationObject(type="circle", color="red")
        ],
        animations=[
            Animation(type="fade_in", target="circle", duration=1.0)
        ],
        background_color="black"
    )
    
    assert len(scene.objects) == 1
    assert len(scene.animations) == 1
    assert scene.background_color == "black"


def test_animation_scene_empty():
    """Test creating an empty AnimationScene."""
    scene = AnimationScene()
    
    assert len(scene.objects) == 0
    assert len(scene.animations) == 0
    assert scene.background_color == "black"


def test_invalid_animation_type():
    """Test that invalid animation types are rejected."""
    with pytest.raises(ValidationError):
        AnimationObject(type="invalid_type")


def test_invalid_animation_action():
    """Test that invalid animation actions are rejected."""
    with pytest.raises(ValidationError):
        Animation(type="invalid_action", target="circle")


def test_scene_json_serialization():
    """Test that scenes can be serialized to JSON."""
    scene = AnimationScene(
        objects=[AnimationObject(type="circle")],
        animations=[Animation(type="fade_in", target="circle")]
    )
    
    json_data = scene.model_dump()
    
    assert "objects" in json_data
    assert "animations" in json_data
    assert len(json_data["objects"]) == 1
    assert len(json_data["animations"]) == 1
