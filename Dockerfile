FROM python:3.12-slim
WORKDIR /app
RUN apt-get update && apt-get install -y --no-install-recommends curl && rm -rf /var/lib/apt/lists/*
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
RUN mkdir -p /app/static/assets/vendor && \
    curl -fsSL -o /app/static/assets/vendor/vue.global.prod.js \
    https://unpkg.com/vue@3/dist/vue.global.prod.js
COPY . .
ENV AISFRAME_DB=/data/aisframe.sqlite
ENV AISFRAME_FIXTURES=/app/fixtures
ENV PYTHONPATH=/app/backend
# 跳号断片口径（可在此拍板甲/乙；一经落库执行以站内记录为准）
ENV AISFRAME_FRAG_SKIP_POLICY=quarantine_draft
EXPOSE 15441
CMD ["uvicorn", "aisframe.app:app", "--host", "0.0.0.0", "--port", "15441"]