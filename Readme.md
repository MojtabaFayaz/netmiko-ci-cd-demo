# Network Automation CI/CD Demo

![CI/CD](https://github.com/MojtabaFayaz/netmiko-ci-cd-demo/actions/workflows/python-tests.yml/badge.svg)

## Project Overview

A network automation portfolio project integrating Python, Netmiko, GitHub Actions and Docker to demonstrate automated network operations and multi-stage CI/CD workflows.

The project combines network automation principles with DevOps practices, focusing on code quality, repeatability, secure credential management and release validation.

## Key Features

- Python-based network automation using Netmiko
- JSON-based network device inventory
- Network device checks and configuration workflows
- Environment-based credential management
- Automated code quality checks using Ruff
- Python syntax and JSON validation
- Automated artifact packaging
- Multi-stage CI/CD pipeline
- Release artifact verification
- Automated unit testing with pytest
- Docker image builds and smoke tests
- Automated image publishing to GitHub Container Registry (GHCR)

## Technologies

- Python 3.13
- Netmiko
- GitHub Actions
- YAML
- JSON
- Ruff
- pytest
- Docker
- GitHub Container Registry (GHCR)
- Linux / Ubuntu

## CI/CD Pipeline Architecture

```mermaid
flowchart TD
    A[Push / Pull Request / Manual Trigger] --> B[Test]
    B --> C[Package]
    C --> D[Deploy Demo]
    D --> E[Release Verification]
    B --> F[Docker Build]
    F --> G[Smoke Test]
    G --> H{Push to main?}
    H -->|Yes| I[GHCR Login]
    I --> J[Tag and Push]
    J --> K[GitHub Container Registry]
    K -.-> L[Manual Pull on Ubuntu]
    H -->|No| M[Skip Publishing]
```

### Stage 1: Test

- Install Python dependencies
- Perform Ruff linting
- Validate Python syntax
- Validate JSON inventory
- Run pytest unit tests

### Stage 2: Package

- Package the automation script
- Include device inventory and dependencies
- Upload the release artifact

### Stage 3: Deploy Demo

- Download the release artifact
- Install required dependencies
- Validate packaged files
- Verify Netmiko availability

### Parallel Stage: Docker Build and Publish

- Build the Docker image after the Test job succeeds.
- Run a smoke test to verify that Netmiko can be imported inside the container.
- On pushes to `main` only, authenticate to GHCR using the temporary `GITHUB_TOKEN`, tag the image and publish it.
- Publishing is skipped for feature branch pushes, pull requests and manual triggers.

## Repository Structure

```text
netmiko-ci-cd-demo/
├── .github/
│   └── workflows/
│       └── python-tests.yml
├── Network_Connect_CI.py
├── devices.json
├── requirements.txt
├── Dockerfile
└── Readme.md
```

## Security Considerations

- No hardcoded credentials
- Environment-based authentication
- Sample device inventory
- GitHub-hosted runners
- Read-only repository contents permissions
- Package write permission scoped to the Docker build job
- Temporary GitHub token for registry authentication
- Publishing restricted to pushes to `main`

## Getting Started

Clone the repository:

```bash
git clone https://github.com/MojtabaFayaz/netmiko-ci-cd-demo.git
cd netmiko-ci-cd-demo
pip install -r requirements.txt
```

The CI/CD workflow runs automatically on pushes and pull requests and can also be triggered manually through GitHub Actions.

## Public Demo Scope

The public pipeline demonstrates automated validation, packaging and release verification without connecting to live network infrastructure.

The workflow includes automated unit tests and a container import smoke test. Live-device deployment and end-to-end network connectivity validation remain outside the current public pipeline scope.

## Docker Setup and Usage

The Netmiko automation project has been containerised using Docker to provide a consistent, portable and reproducible execution environment.

### Build the Docker Image

```bash
docker build -t netmiko-demo .
```

### Run an Isolated Test

```bash
docker run --network none \
  -e NETMIKO_USERNAME=demo \
  -e NETMIKO_PASSWORD=demo \
  -e APPLY_CHANGES=no \
  netmiko-demo
```

### Key Features

- Lightweight Python 3.13 Slim base image.
- Automated dependency installation.
- Environment variables for credentials.
- No hardcoded credentials in the Dockerfile.
- JSON-based network device inventory.
- Connection timeout and exception handling.
- Reproducible containerised execution.

### Validation

The Docker image was successfully built and tested in an isolated container. The application loaded the device inventory and handled connection timeouts as expected.

## Pull the Published Image

The CI workflow publishes the image to GHCR after successful tests and a container smoke test on pushes to `main`.

```bash
docker pull ghcr.io/mojtabafayaz/netmiko-demo:latest
docker image ls
```

Use `sudo` if required by your local Docker configuration. Registry authentication may be required depending on package visibility and access permissions.

To verify Netmiko inside the downloaded image:

```bash
docker run --rm --network none ghcr.io/mojtabafayaz/netmiko-demo:latest python -c "import netmiko; print('Netmiko ready')"
```

The image was successfully published to GHCR and pulled onto a separate Ubuntu VM. The `latest` tag is mutable; it does not identify an immutable release.

## Next Steps

- Explore Kubernetes Pods, Deployments, Services and networking.
- Explore Terraform for infrastructure as code.
- Validate connectivity against lab network devices.
- Introduce immutable image version tags.
- Explore AI infrastructure and networking.

## Author

**Mojtaba Fayaz**

Principal Data Centre Engineer

Network Infrastructure | Cloud Networking |
Network Automation | DevOps
