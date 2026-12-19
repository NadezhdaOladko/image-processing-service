# Image Processing Service

An asynchronous image processing service built with Python, Flask, Celery, and Redis.

The application allows users to upload multiple images, apply a Gaussian blur effect, and receive the processed images by email. It also supports email subscriptions and scheduled weekly newsletters.

## Features

- Upload multiple images for asynchronous processing.
- Apply Gaussian blur using Pillow.
- Track processing progress and task status.
- Receive processed images by email.
- Subscribe to and unsubscribe from email newsletters.
- Send weekly newsletters to subscribers using Celery Beat.

## Tech Stack

- **Python**
- **Flask** — web application and REST API.
- **Celery** — asynchronous task processing.
- **Redis** — message broker and result backend.
- **Celery Beat** — scheduled tasks.
- **Flower** — Celery monitoring.
- **Pillow** — image processing.
- **SQLite** — subscriber storage.
- **SMTP** — email delivery.
- **python-dotenv** — environment configuration.
- **pytest** — automated testing.

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/NadezhdaOladko/image_processing_service.git
cd image_processing_service
```

### 2. Create and activate a virtual environment

```bash
python -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file from the example:

```bash
cp .env.example .env
```

Configure the following variables:

```dotenv
REDIS_URL=redis://localhost:6379/0

MAIL_SERVER=smtp.gmail.com
MAIL_PORT=587
MAIL_USE_TLS=True
MAIL_USERNAME=your-email@gmail.com
MAIL_PASSWORD=your-app-password

UPLOAD_FOLDER=uploads
```

For Gmail, use an App Password instead of your regular account password.

**Important:** Never commit your actual `.env` file or expose email credentials in the repository.

## Running the Application

The application requires Redis, Flask, a Celery worker, and Celery Beat.

### 1. Start Redis

Make sure Docker is running.

For the first launch, create and start a Redis container:

```bash
docker run -d \
  --name my-redis \
  -p 6379:6379 \
  redis
```

For subsequent launches, start the existing container:

```bash
docker start my-redis
```

### 2. Start the Flask application

In a separate terminal:

```bash
python run.py
```

### 3. Start the Celery worker

In another terminal:

```bash
celery -A celery_app.celery worker
```

### 4. Start Celery Beat

In another terminal:

```bash
celery -A celery_app.celery beat
```

Celery Beat schedules the weekly newsletter for Mondays at 09:00 (Asia/Almaty).

### 5. Start Flower (optional)

To monitor Celery tasks and workers, run:

```bash
celery -A celery_app.celery flower
```

Open the Flower dashboard in your browser:

```text
http://127.0.0.1:5555
```

Once all components are running, open the application in your browser:

```text
http://127.0.0.1:5000
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Web interface |
| POST | `/blur` | Upload images and start asynchronous processing |
| GET | `/status/<group_id>` | Retrieve processing progress and task status |
| POST | `/subscribe` | Subscribe an email address to the newsletter |
| POST | `/unsubscribe` | Unsubscribe an email address from the newsletter |

### POST `/blur`

Accepts multipart form data:

- `images` — one or more image files.
- `email` — recipient email address.

Returns HTTP `202 Accepted` and a task group ID:

```json
{
  "group_id": "..."
}
```

### GET `/status/<group_id>`

Returns processing information:

```json
{
  "total": 3,
  "completed": 2,
  "failed": 0,
  "progress": 66.67,
  "finished": false
}
```

### POST `/subscribe`

Accepts an email address.

- `201 Created` — subscription successful.
- `400 Bad Request` — email is missing.
- `409 Conflict` — email is already registered.

### POST `/unsubscribe`

Accepts an email address.

- `204 No Content` — subscription successfully removed.
- `400 Bad Request` — email is missing.
- `404 Not Found` — email is not registered.

## Running Tests

Run the test suite from the project root:

```bash
pytest
```

Tests cover image processing, file uploads, Celery tasks, email delivery, and subscription endpoints.

## Project Structure

```text
image_processing_service/
├── app/
│   ├── routes/
│   ├── services/
│   ├── static/
│   ├── templates/
│   ├── tasks/
│   ├── database.py
│   └── __init__.py
├── tests/
├── .env.example
├── .gitignore
├── celery_app.py
├── config.py
├── requirements.txt
├── run.py
└── README.md
```