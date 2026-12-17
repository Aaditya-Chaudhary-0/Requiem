# Requiem

**Application Health Monitoring & Automated Deployment Recovery**

Requiem is a Python-based tool being developed to monitor web applications, detect sustained failures, and automatically recover failed deployments by restoring a previously verified release.

The aim is to reduce downtime and make deployments more reliable without requiring a complex orchestration platform.

> **Project status:** Early development. The health-monitoring prototype is in progress. Deployment management and automatic rollback are planned features, not yet implemented.

## Why Requiem?

A new deployment can introduce errors even when it starts successfully. Manually identifying the issue and restoring an earlier version takes time.

Requiem aims to automate this workflow by monitoring application health, validating new releases, and making controlled recovery decisions.

## Current progress

- [x] Basic FastAPI application for testing.
- [x] Continuous HTTP health checks.
- [x] HTTP status, connection failure and timeout handling.
- [x] Consecutive failure detection.
- [x] Basic health state tracking: `UNKNOWN`, `HEALTHY`, and `UNHEALTHY`.
- [ ] State-transition events and structured logging.
- [ ] Configurable monitoring and automated tests.
- [ ] Persistent release and deployment history.
- [ ] Managed process supervision and deployment verification.
- [ ] Automatic rollback and recovery verification.

## Intended workflow

```mermaid
flowchart TD
    A[Deploy new version] --> B[Verify application health]
    B --> C{Verification passed?}
    C -->|Yes| D[Promote to known-good release]
    C -->|No| E{Verified rollback target available?}
    E -->|Yes| F[Restore previous release]
    E -->|No| G[Report failure and request intervention]
    F --> H[Verify recovery]
    H --> I{Recovery successful?}
    I -->|Yes| J[Record rollback success]
    I -->|No| G
```

Requiem will run independently of the application it monitors. Automatic rollback is intended for failed deployment verification, with bounded attempts and no rollback when a verified previous release is unavailable. HTTP health checks alone cannot detect every logical application error.

## Technology stack

| Technology | Purpose |
| --- | --- |
| Python | Core monitoring and recovery engine |
| Requests | HTTP health checks |
| FastAPI & Uvicorn | Test application |
| SQLite (planned) | Release and deployment history |
| Python subprocess (planned) | Local process supervision |
| Pytest (planned) | Automated testing |

## Running the current prototype

From the project root, install the prototype dependencies:

```bash
python -m pip install requests fastapi uvicorn
```

Start the FastAPI test application:

```bash
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

In a separate terminal, run the monitor:

```bash
python monitor/monitor.py
```

The current monitor checks `http://127.0.0.1:8000/health`, waits five seconds after each check, and marks the application unhealthy after three consecutive failures. A successful HTTP 200 response resets the failure counter. Stop the test application or simulate a failed health response to test failure detection.

## Roadmap

| Phase | Goal | Status |
| --- | --- | --- |
| 1 | Health monitoring and state management | In progress |
| 2 | Configuration, structured logging and unit tests | Planned |
| 3 | Release registry and persistent deployment records | Planned |
| 4 | Local process supervision and deployment management | Planned |
| 5 | Automated rollback and recovery verification | Planned |
| 6 | Integration tests, packaging and documentation | Planned |

The initial scope is a single locally managed application. Support for multiple services, remote deployment agents and CI/CD integrations may be explored after the core system is reliable.

## Development

Requiem is an ongoing engineering project built incrementally to explore backend systems, deployment reliability, fault detection, process management and recovery mechanisms. This README will evolve alongside the implementation.

