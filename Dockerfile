FROM python:3.12-slim

WORKDIR /app

COPY app.py .

HEALTHCHECK --interval=30s --timeout=5s --start-period=10s --retries=3 \
    CMD python -c "import os,time,sys; p='/tmp/clouddesk.heartbeat'; sys.exit(0 if os.path.exists(p) and time.time()-os.path.getmtime(p)<25 else 1)"

CMD ["python", "app.py"]
