# MirAI Cluster Node – Kali-based Docker image

FROM kalilinux/kali-rolling:latest

LABEL maintainer="MirAI"
LABEL description="MirAI cluster node – Kali Linux base with Python AI stack"

# System packages
RUN apt-get update && apt-get install -y --no-install-recommends \
    python3 python3-pip python3-venv \
    git curl wget \
    nmap \
    openssh-client \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# Python dependencies
COPY requirements.txt .
RUN pip3 install --no-cache-dir -r requirements.txt

# Copy source
COPY . .

# Data directories
RUN mkdir -p data/conversations data/learned data/models_cache data/agent_outputs

ENV PYTHONUNBUFFERED=1

CMD ["python3", "-m", "telegram.bot"]
