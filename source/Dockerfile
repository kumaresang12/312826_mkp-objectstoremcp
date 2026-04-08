# ---------- Stage 1: Build ----------
FROM python:3.12-slim as builder

WORKDIR /build

# Copy all source + assets into builder
COPY . .

# Install dependencies into builder so we can run compileall
RUN pip install --no-cache-dir -r requirements.txt

# Compile all Python files to bytecode (pyc)
RUN python -O -m compileall -b .

# Remove all .py sources and __pycache__ dirs so only .pyc remain
RUN find . -type f -name "*.py" -delete && \
    find . -type d -name "__pycache__" -exec rm -rf {} +

# ---------- Stage 2: Final ----------
FROM python:3.12-slim

WORKDIR /app

# Copy only requirements and install them in final image
COPY --from=builder /build/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt


# Copy the compiled bytecode + all non-Python assets from builder
# (The builder stage has already removed .py and __pycache__)
COPY --from=builder /build/ ./

# Expose the port your MCP server listens on
EXPOSE 8032

# Tell Python to run the compiled file:
CMD ["python", "server.pyc"]
