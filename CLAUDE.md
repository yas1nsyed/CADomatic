# CADomatic

CADomatic turns natural-language prompts into **editable, parametric FreeCAD Python scripts**.

## Understand the project first

At the start of a task, read the files relevant to it before proposing or making changes, and tell the user briefly what you understood. This file is a map, not a substitute for the code. If it disagrees with the code, trust the code and point out the difference.

## Two ways to generate a model

1. **Claude Code + FreeCAD MCP**: you write the FreeCAD code, run it in the user's open FreeCAD, and check the result. No Gemini key or vector store is needed. Use the `freecad-model` skill to build and `freecad-verify` to check.
2. **Built-in Gemini pipeline**: the Python app below calls Gemini with RAG context.

For a request to model a part, use the first way unless the user asks to run the app.

## Layout

| Path | Role |
| --- | --- |
| `main.py` | CLI: prompt, Gemini, `generated/result_script.py`, run in FreeCAD, up to 3 auto-fix retries |
| `app.py` | Gradio web UI. Generates and previews a script, but does not run FreeCAD |
| `app/process.py` | Generation step used by `app.py` |
| `src/llm_client.py` | LangGraph + `gemini-2.5-flash`, FAISS retrieval (k=15) from the Hugging Face repo `Yas1n/CADomatic_vectorstore` |
| `src/run_freecad.py` | Runs the generated script with `freecadcmd`, writes `generated/last_run_log.txt`, opens the GUI |
| `src/load_environment.py` | Loads `.env.local` or `.env`: `GEMINI_API_KEY`, `GEMINI_API_KEY_IMAGE`, `HF_TOKEN` |
| `src/rag_builder.py`, `src/rag_extender.py` | Build and extend the vector store |
| `src/image_compare/vlm_client.py` | Experimental comparison of a render with a reference image |
| `prompts/base_instruction.txt` | FreeCAD modelling rules |
| `prompts/example_code.txt` | Reference code: fasteners, flange, materials, teapot, herringbone gear, and more |
| `generated/` | Output of the latest run (tracked in git) |
| `test/` | pytest tests for `call_model` |

`main.py` sends only `base_instruction.txt` with the user's request. `app/process.py` also sends `example_code.txt`. A change to prompting may need to cover both.

## Commands

```bash
uv sync                  # install dependencies from pyproject.toml / uv.lock
uv run app.py            # web UI
uv run main.py           # CLI (see the platform limitation below)
uv run pytest test       # tests
```

Importing `src/llm_client.py` loads the Gemini client, downloads the vector store and loads the embedding model. So the app and the tests need network access and `GEMINI_API_KEY`, even though the tests mock the retriever and the LLM calls.

`requirements.txt` does not list all dependencies. Use `pyproject.toml`.

## Known limitations

Mention these when they affect a task. Do not fix them unless asked.

- `src/run_freecad.py` hardcodes Windows paths to FreeCAD 1.0.
- `main.py` imports `open_freecad` from `src/run_freecad.py`, whose top-level code runs `freecadcmd` on import. On macOS and Linux the CLI fails there. It also raises on import if `generated/result_script.py` does not exist.
- `run_freecad_script()` in `main.py` reports success for any log that contains `FreeCADGui`, so some real failures can pass.
- `src/image_compare/vlm_client.py` calls the model on import, uses a hardcoded Windows image path, and passes image paths in `additional_kwargs`. Check that images actually reach the model before relying on its output.
- `src/rag_extender.py` and the fastener example in `prompts/example_code.txt` contain the original author's local Windows paths. The fastener example needs `screw_maker.py`, which is not in this repository.

## Safety

- FreeCAD MCP's `execute_code`, `execute_code_async` and `execute_code_headless` run arbitrary Python with the user's permissions. Only run code that serves the user's request, and ask before code deletes or overwrites files, uses the network or starts processes.
- Do not close, delete or overwrite a FreeCAD document or object that you did not create in this session without asking.
- Never print or commit values from `.env` files.
