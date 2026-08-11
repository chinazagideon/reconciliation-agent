# 0009 - Docker compose orchestration

**Status:** Accepted
**Date:** 2026-08-11

## Context
The application is adopting a more distributed architecture, which includes the core application, a database (PostgreSQL), and the swappable AI model sidecar introduced in ADR 0008. Managing these interconnected services manually for local development and testing is becoming increasingly complex, error-prone. I need a reliable and standardized orchestration mechanism to manage these multi-container dependencies and ensure environment parity.

## Decision
I will use Docker Compose as the standard container orchestration tool for local development, testing, and potentially lightweight deployments. We will define all application components, their configurations, environment variables, and dependencies within a `docker-compose.yml` file.

## Consequences
- (+) **Simplified Onboarding:** New developers can spin up the entire application stack, including the database and AI sidecar, with a single `docker-compose up` command, drastically reducing environment setup time.
- (+) **Environment Consistency:** Docker Compose ensures that the application runs identically across different environments, eliminating "works on my machine" issues.
- (+) **Service Discovery & Networking:** Docker Compose automatically handles internal networking and DNS resolution between containers, simplifying secure communication between the core API and its dependencies.
- (-) **Learning Curve:** Developers must possess or acquire a baseline understanding of Docker and Docker Compose concepts.
- (-) **Resource Overhead:** Running multiple services inside Docker containers locally consumes more system resources (CPU, RAM) compared to running them natively on the host machine.
