# Learning Rule (read first)

- Agents must NOT write implementations of core RAG logic: document parsing, chunking, embedding and indexing, retrieval,
  hybrid search and reranking, prompt assembly and citations, evaluation metrics, hint and review prompts, concept linking.
- For core tasks, agents may: create the function signature with a docstring stating the goal and the book pages, write the
  tests the implementation must pass, explain concepts, and review the builder's code. Leave the body as `raise NotImplementedError`.
- Agents may write the surroundings: project layout, CLI wiring, configuration, downloading, file handling, UI plumbing, test fixtures.
- If asked to write a core piece anyway, confirm with the builder once before doing it.
- When reviewing, point to the problem and the relevant book section rather than pasting the fix.

# Coding Guidelines

- Write simple, efficient, minimal Python. Prefer plain functions and modules. Straightforward code beats clever code.
- Target Python 3.13 only. Use modern syntax (`X | None`, `match`, built-in generics). No compatibility shims for older versions.
- Type-hint every function signature and dataclass field. `pyright` must pass. Do not annotate obvious local variables.
- Use `@dataclass(slots=True, kw_only=True)` for records. Give fields useful defaults; at call sites pass only non-default fields, by name.
  Use `frozen=True` unless the record is built up incrementally.
- Do not use class inheritance, abstract base classes, metaclasses or mixins. Use a `Protocol` only at a real boundary with
  more than one implementation.
- Avoid classes that hold no state; use module functions instead.
- Avoid adding named variables for trivial expressions, especially when the value is used only once.
- Avoid trivial single-line wrapper functions and single-field wrapper classes.
- Avoid deep comprehensions, `functools` chains, lambdas stored in variables and decorators written for the project. Prefer plain loops.
- Do not add obvious comments or docstrings that restate the signature. Comment why, not what.
- Do not use global mutable state. Pass configuration explicitly.
- Perform error checks as early as possible: configuration, API keys, model availability, source downloads and file parsing are
  checked at startup or ingest time. After that, normal code should not fail; do not wrap it in defensive checks.
- Raise exceptions with clear messages only for invalid external input (files, network, user config, LLM responses) and initialization
  failures. Do not define custom exception hierarchies.
- Never use a bare `except` and never swallow exceptions. Do not catch an exception just to re-raise or log it.
- Use `assert` for programmer errors and internal invariants, never for user input.
- Do not duplicate validation that a library already performs (LanceDB, LiteLLM, PyMuPDF).
- Every new dependency needs a reason. Ask before adding one. Do not add RAG frameworks (LangChain, LlamaIndex).
- Avoid needless memory use: stream large files, batch embedding calls, load models once, do not re-index unchanged sources.
- Always review code for performance issues before considering work complete.
- Fix the demonstrated root cause of failures. Do not silence them with retries, sleeps, broad excepts or skipped tests.
- Line length is 120 characters. Do not split expressions across lines when they fit.

# Data and Licensing

- Never commit `data/`, downloaded sources, indexes, API keys or `.env` files.
- Every source and every chunk records its source name, URL, license and attribution. Answers show attribution.
- Do not copy third-party content into the repo. Ship source manifests and download code, not content.

# Checks

Run before considering work complete; all must pass:

- `uv run ruff format`
- `uv run ruff check`
- `uv run pyright`
- `uv run pytest`

Evaluation runs (LLM calls) are separate and are not required for every change.

# Documentation Guidelines

- Keep contributor rules generic. Put implementation details, limits and commands in the relevant documentation.
- Describe the current design and remaining limitations. Remove obsolete workarounds and stories about earlier versions.
- Keep Markdown documentation short, precise and focused on user-facing behavior and measured results.
  Avoid obvious Python conventions and internal plumbing.
