# Setup Project

This project is a REST API built with FastAPI and Python. It provides user management, authentication, and Pokémon management functionalities.

Users can register, log in to obtain an access token, and manage their own Pokémon. The API follows Clean Architecture principles and uses SQLAlchemy for database interactions.

The application is containerized with Docker, making it easy to set up and run in different environments.


### Badges

[![CircleCI](https://dl.circleci.com/status-badge/img/circleci/Ls6QV9Cnom7RgSZSosF5Yf/GLvh4NKbCeRJrZxewywSvr/tree/main.svg?style=svg)](https://dl.circleci.com/status-badge/redirect/circleci/Ls6QV9Cnom7RgSZSosF5Yf/GLvh4NKbCeRJrZxewywSvr/tree/main)
[![Coverage Status](https://coveralls.io/repos/github/harolajc/setup-project/badge.svg?branch=main)](https://coveralls.io/github/harolajc/setup-project?branch=main)

## Features

- Create User
- Get All Users
- Get User by ID
- Update User
- Delete User
- Login to Obtain an Access Token

- Create Pokémon for a User
- Get All Pokémon by User ID
- Get Pokémon by ID

## Prerequisites

- Docker installed and accessible without sudo privileges.
- Docker Compose installed and accessible without sudo privileges.
- Available ports: 8000 (API) and 3307 (MySQL, if exposed).

## How to Run the App

```bash
docker compose up -d --build
```

## How to Run the Tests

```bash
docker compose run --rm tests
```

## Areas to Improve

- The test database should use MySQL instead of SQLite.
- Error responses should be improved.
- Mocking of external APIs should be moved to separate functions.
- Seed data should be added to make it easier to test and explore the application.

## Technologies

- Python: 3.13
- FastAPI: 0.165.0
- SQLAlchemy
- MySQL
- SQLite

## Decisions Made

- **Clean Architecture:** To make the application easier to maintain and allow future changes without affecting the entire codebase.
- **SQLAlchemy:** Because it is a popular ORM for Python that makes database interactions easier. It also supports different databases, such as MySQL and SQLite.
- **Docker:** To make the application portable and ensure it can run in different environments with the same configuration.
- **pytest:** Because it is a popular testing framework for Python that makes it easy to write, organize, and run automated tests.

## Documentation

- API Documentation: http://localhost:8000/docs

## Environment Variables

Environment variables must be defined before running the application.

See `.env.example` for an example of the required values.