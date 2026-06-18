---
name: json-to-pydantic
description: Converts raw JSON data snippets or API responses into structured, strongly-typed Python data models using Pydantic.
---

# JSON to Pydantic Skill

This skill helps convert raw JSON data into structured Python classes using Pydantic.

## Instructions
1. **Analyze the Input**: Look closely at the JSON object provided by the user.
2. **Follow the Example**: Review the reference pairing inside `examples/` to match class structures and data behaviors.
   - Input Example: `examples/input_data.json`
   - Output Example: `examples/output_model.py`
3. **Style Guidelines**:
   - Use `PascalCase` for all generated class names.
   - If a field is null or can be missing, default it to `None`.