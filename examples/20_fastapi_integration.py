"""
HTTP Server — run multiple agents behind HTTP with persistent sessions.

Usage:
    uv pip install . fastapi uvicorn sse-starlette    # in a clone of the repository
    uvicorn agentpipe.server:app

Then:
    # OpenAI-compatible — use with any OpenAI SDK/client
    curl http://localhost:8000/v1/chat/completions \
      -H 'Content-Type: application/json' \
      -d '{"model":"kilo/kilo-auto/free","messages":[{"role":"user","content":"Write tests"}]}'

    # Native API — create and call named agents
    curl -X POST http://localhost:8000/agents \
      -H 'Content-Type: application/json' \
      -d '{"name":"writer","provider":"kilo"}'
    curl -X POST http://localhost:8000/agents/writer/generate \
      -H 'Content-Type: application/json' \
      -d '{"prompt":"Write unit tests"}'

See agentpipe/server.py for the full implementation.
"""

# This is a usage reference — the server runs as:
#   uvicorn agentpipe.server:app
# Or via Docker:
#   docker compose up
