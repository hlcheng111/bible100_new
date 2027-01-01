FROM python:3.12-slim

WORKDIR /app
COPY . /app

# Optional: install pymupdf only if you plan to run PDF extraction inside NAS container
# RUN pip install --no-cache-dir pymupdf

EXPOSE 8787

# Set KNOWLEDGE_HUB_TOKEN in docker-compose.yml or environment when exposing on LAN/Tailscale
CMD ["sh", "-c", "python server.py --host 0.0.0.0 --port 8787 --token \"${KNOWLEDGE_HUB_TOKEN:-changeme}\""]
