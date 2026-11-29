---
name: freecad-verify
description: Check a model in the user's running FreeCAD against the requested dimensions and, optionally, a reference image or drawing, using the FreeCAD MCP server. Use after building or changing a part, or when the user asks to verify, review or compare a model.
---

# Verify a FreeCAD model

If the `freecad` tools are unavailable, say that the model could not be verified.

## 1. Geometry

Recompute the document, then run `execute_code` with `include_screenshot=False` to print, for each final object:

- `Shape.isNull()`, `Shape.isValid()` and `len(Shape.Solids)`
- bounding box lengths and volume
- the object's `State`, to find features that failed to recompute

Check for unintended overlaps between separate parts with `a.Shape.common(b.Shape).Volume`. A fused part should normally be one solid.

## 2. Requirements

Compare every requested dimension, count and position with measured values: radii, hole count, pitch circle diameter, thickness, overall size. A bounding box alone does not prove that internal features are right. Check that cuts actually removed material.

## 3. Design tree

Use `get_objects` to confirm that features have meaningful names, that dimensions are editable where expected, and that only intended objects are visible.

## 4. Visual check

Use `get_view` with `Isometric`, plus `Top`, `Front` or `Right` as needed to show the features.

If the user gave a reference image or drawing, read it and compare shape, features, proportions and positions. Ignore colour, texture and surface finish. List the differences as concrete changes to the model. Do not infer exact dimensions from a photo that has no scale.

## 5. Report

Give a short list of checks with expected value, measured value and pass or fail. Say what could not be checked. Do not change the model during a verification-only request. After a build, fix failures and verify again, stopping to explain if the same check fails 3 times.
