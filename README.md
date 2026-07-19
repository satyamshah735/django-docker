# Django Tutorial Project

This is a Dockerized Django environment featuring Postgres, Redis, Mailpit, and Poetry for package management.

## 🚀 Quick Start

### 1. Initialize the Application

Before starting, create your environment configuration:

```bash
cp html/.env.example html/.env
```

(Ensure you generate a secure `SECRET_KEY` in your `.env` file!)

### 2. Start the Environment

To build the images and start all services in the background:

```bash
bash start-docker.sh
```

### 3. Stop the Environment

To stop all running containers:

```bash
bash start-docker.sh stop
```

### 4. Access the Container CLI

To run Django management commands (like migrations) or use Poetry inside the container:

```bash
bash app-cli.sh
```

Example commands:

```bash
python manage.py migrate
poetry add djangorestframework
```

## 📦 Managing Dependencies with Poetry

This project uses Poetry instead of pip or `requirements.txt`. It functions exactly like Composer in PHP.

- Add a package: `poetry add <package>`
- Add a dev package: `poetry add --group dev <package>`
- Lock dependencies: `poetry lock`

**Note:** If you add a package using the CLI script, a `poetry.lock` file will be generated in your `html` folder. Restarting the Docker container (`bash start-docker.sh`) will rebuild the image with the new locked dependencies.

## 🛠 Services & Ports

| Service     | Internal Hostname | External Port              | Description               |
|------------|--------------------|----------------------------|---------------------------|
| Django API | api-server         | http://localhost:8000      | Your web application.     |
| Mailpit UI | mailpit-server     | http://localhost:8025      | Email testing dashboard.  |
| Postgres   | postgres-server    | 5432                       | Relational database.      |
| Redis      | redis-server       | 6379                       | Cache and message broker. |