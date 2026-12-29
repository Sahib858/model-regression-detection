FROM python:3.11-slim

WORKDIR /app

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

COPY pyproject.toml requirements.txt README.md ./
COPY src ./src
COPY prompts ./prompts
COPY data/golden ./data/golden
COPY config ./config

RUN pip install --no-cache-dir -r requirements.txt && pip install --no-cache-dir -e .

# Runtime secrets and gates. Pass these with -e or GitHub Actions secrets.
ENV OPENAI_API_KEY=""
ENV OPENAI_MODEL="gpt-4o-mini"
ENV OPENAI_JUDGE_MODEL="gpt-4o-mini"
ENV SLACK_WEBHOOK_URL=""
ENV PROMPT_PATH="prompts/v1.yaml"
ENV GOLDEN_DATASET_PATH="data/golden/v1.json"
ENV THRESHOLDS_PATH="config/thresholds.yaml"

ENTRYPOINT ["mrd"]
CMD ["inspect"]
