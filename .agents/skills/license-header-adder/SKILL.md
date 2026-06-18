---
name: license-header-adder
description: Adds the standard open-source license header to new source files. Use this when creating or updating code files that require copyright attribution.
---

# License Header Adder Skill

This skill ensures that all source files have the correct copyright header.

## Instructions
1. **Read the Template**: First, read the static content of the header template file located at `resources/HEADER_TEMPLATE.txt`.
2. **Prepend to File**: Prepend the target file content with the template content.
3. **Modify Comment Syntax**: 
   - For C-style languages (Java, JS, TS), keep the `/* ... */` block as is.
   - For Python or Shell, convert the block to use `#` comments.