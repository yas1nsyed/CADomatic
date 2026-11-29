---
name: freecad-model
description: Create or modify a parametric CAD part in the user's running FreeCAD through the FreeCAD MCP server, following CADomatic's modelling rules. Use when the user asks to model, design, generate or change a part or assembly, such as a flange, bracket, gear or fastener.
---

# Model a part in FreeCAD

## 1. Check the connection

Call `get_rpc_status` from the `freecad` MCP server.

- If the `freecad` tools are not available, or the connection fails, stop and point the user to the "Use CADomatic with Claude Code" section of `README.md`. Usually FreeCAD is closed or **Start RPC Server** has not been clicked.
- If the status reports a version mismatch, tell the user which side to update.
- Do not silently switch to the Gemini pipeline or claim that a model was built.

## 2. Load the project's rules

- Read `prompts/base_instruction.txt` and follow it.
- Search `prompts/example_code.txt` for the part type or operation. Read the matching section and use it as the template when the file says to. Do not load the whole file if one section is enough.

Adjustments when working through MCP:

- Call `execute_code` directly. Do not add the screenshot, `time.sleep` or `__main__` wrapper code used by the app.
- Check the installed FreeCAD version. The rules target FreeCAD 1.0.
- Where an example conflicts with the rules, the rules win. In particular, prefer parametric document objects (`Part::Box`, `Part::Cylinder`, `Part::Cut`, `Part::Fuse`) so that dimensions and placements stay editable in the design tree. Use `Part::Feature` with a fixed shape only when no parametric object can express the geometry, and tell the user which features are not editable.

## 3. Settle dimensions

List the dimensions in millimetres. If a missing value changes the design significantly, ask. Otherwise choose a sensible default and say that you assumed it.

## 4. Build

- Use `list_documents` first. Create a new, descriptively named document unless the user wants to change an existing one. FreeCAD can rename a new document, so use the returned name afterwards.
- For an existing model, inspect it with `get_objects` and edit the affected features instead of rebuilding it.
- Use `execute_code` with `rollback=True`. Put the main dimensions in named variables at the top. Build complex parts in stages.
- `create_object` and `edit_object` are fine for single, simple changes.
- For heavy sweeps, lofts, threads or large booleans that could freeze or crash the GUI, consider `execute_code_headless`.
- If a call times out and is `still_running`, poll `get_task_status` before retrying.
- If a call fails, read the error, inspect the document, and fix the cause. After 3 failed attempts at the same step, stop and explain.

## 5. Verify

Follow the `freecad-verify` skill. A script that runs without errors is not proof that the geometry is right.

## 6. Save the script

CADomatic's output is a reusable script. Save the final, complete code that rebuilds the part from an empty FreeCAD session to `generated/<part_name>.py`, including later edits. Do not overwrite an existing file without asking. `generated/result_script.py` belongs to the app, so leave it unless the user asks.

Include the imports the script needs, and guard GUI-only calls with `if App.GuiUp:`.

## 7. Report

State what was built, the main dimensions, assumed values, the verification results, any non-editable features and the script path.
