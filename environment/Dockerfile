FROM python:3.11-slim

WORKDIR /workspace

RUN apt-get update && apt-get upgrade -y && apt-get install -y --no-install-recommends \
    git \
    curl \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Copy input artifacts into the container at the expected path
COPY input_artifacts/ /task/input_artifacts/

# Create required output and log directories
RUN mkdir -p /output /logs/verifier /logs/agent

CMD ["bash"]
