FROM python:3.11-slim

# NOTE: the one non-pip requirement. rapidocr-onnxruntime depends on opencv-python,
# which loads libGL and glib at import time; python:3.11-slim ships neither.
RUN apt-get update \
    && apt-get install -y --no-install-recommends libgl1 libglib2.0-0 \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app
COPY requirements.txt pyproject.toml ./
COPY src ./src
RUN pip install --no-cache-dir -r requirements.txt
COPY models ./models

RUN useradd --create-home app
USER app
EXPOSE 8000
CMD ["uvicorn", "medi_parse.api:app", "--host", "0.0.0.0", "--port", "8000"]
