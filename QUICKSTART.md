# Quick Start: Generating Manim Code from Schema

## 🎯 Three Ways to Generate Manim Code

### 1. **Python Script (Manual Creation)**

```python
from src.slm_schema import AnimationScene, AnimationObject, Animation
from src.generator import ManimCodeGenerator

# Define your animation
scene = AnimationScene(
    objects=[
        AnimationObject(type="circle", color="blue", position=(-3, 0, 0))
    ],
    animations=[
        Animation(type="move", target="circle", end_position=(3, 0, 0), duration=2)
    ]
)

# Generate Manim code
generator = ManimCodeGenerator()
manim_code = generator.generate(scene)
print(manim_code)
```

### 2. **From JSONL Dataset**

```python
import json
from src.slm_schema import AnimationScene
from src.generator import ManimCodeGenerator

# Load from file
with open("data/examples.cleaned.jsonl") as f:
    data = json.loads(f.readline())

# Convert to schema and generate
scene = AnimationScene(**data['animation'])
generator = ManimCodeGenerator()
manim_code = generator.generate(scene)
```

### 3. **Via FastAPI Server**

Start the server:
```bash
uvicorn src.api:app --reload
```

Make a POST request to `http://localhost:8000/generate`:
```json
{
  "scene": {
    "objects": [
      {"type": "circle", "color": "blue", "position": [-3, 0, 0]}
    ],
    "animations": [
      {"type": "move", "target": "circle", "end_position": [3, 0, 0], "duration": 2}
    ]
  },
  "render": false
}
```

## 📋 Schema Reference

### Available Object Types
- `circle` - Circle shape
- `square` - Square shape
- `rectangle` - Rectangle shape
- `text` - Text object (requires `text_content`)
- `arrow` - Arrow shape

### Available Animation Types
- `move` - Move object (requires `end_position`)
- `scale` - Scale object (requires `scale_factor`)
- `rotate` - Rotate object (requires `angle`)
- `fade_in` - Fade in object
- `fade_out` - Fade out object
- `color_change` - Change color (requires `color`)
- `write` - Write text animation

### Object Properties
```python
AnimationObject(
    type="circle",           # Required
    color="blue",            # Default: "white"
    position=(0, 0, 0),      # Default: (0, 0, 0)
    scale=1.0,               # Default: 1.0
    text_content="Hello"     # Only for type="text"
)
```

### Animation Properties
```python
Animation(
    type="move",                    # Required
    target="circle",                # Required: object variable name
    duration=2.0,                   # Default: 1.0
    end_position=(3, 0, 0),        # For move
    scale_factor=2.0,              # For scale
    angle=90,                      # For rotate
    color="red"                    # For color_change
)
```

## 🎬 Rendering the Generated Code

### Option 1: Save and Render Manually
```python
# Save generated code
with open("my_scene.py", "w") as f:
    f.write(manim_code)

# Render with manim CLI
# manim -pql my_scene.py GeneratedScene
```

### Option 2: Use the Renderer Class
```python
from src.render import ManimRenderer

renderer = ManimRenderer()
video_path = renderer.render(manim_code, quality="medium")
print(f"Video saved to: {video_path}")
```

### Option 3: API with Auto-Render
```json
{
  "scene": { ... },
  "render": true,
  "quality": "medium"
}
```

## 🔧 Common Tasks

### Add Objects to Scene
```python
scene.objects.append(
    AnimationObject(type="square", color="red", position=(2, 0, 0))
)
```

### Add Animation
```python
scene.animations.append(
    Animation(type="fade_in", target="square", duration=1.0)
)
```

### Change Background
```python
scene.background_color = "white"  # or "black", any Manim color
```

### Validate Schema
```python
# Pydantic will auto-validate
try:
    scene = AnimationScene(**data)
except ValidationError as e:
    print(f"Invalid schema: {e}")
```

## 🚀 Running the Demo

```bash
# Run the complete demo
python demo_generator.py

# Check generated scenes
ls generated_scenes/

# Render a generated scene
manim -pql generated_scenes/my_scene.py GeneratedScene
```

## 📚 Files Generated

- `generated_scenes/*.py` - Manim scene files ready to render
- `media/` - Rendered videos (after running manim CLI)
- `schema/slm_json_schema.json` - JSON schema specification

## 🐛 Troubleshooting

**Issue**: Module not found errors
```bash
pip install -r requirements.txt
```

**Issue**: Manim colors not recognized
```python
# Use uppercase Manim color constants
color="BLUE"  # ✅ Correct
color="blue"  # ❌ Will fail in Manim
```

**Issue**: Animation target not found
```python
# Target must match object variable name
AnimationObject(type="circle", ...)  # creates variable "circle"
Animation(target="circle", ...)      # ✅ Correct
Animation(target="my_circle", ...)   # ❌ Won't work
```
