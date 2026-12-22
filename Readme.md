# Network Automation CI/CD Demo

![CI/CD](https://github.com/MojtabaFayaz/netmiko-ci-cd-demo/actions/workflows/python-tests.yml/badge.svg)

## Project Overview

A network automation portfolio project integrating Python, Netmiko and GitHub Actions to demonstrate automated network operations and multi-stage CI/CD workflows.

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

## Technologies

- Python 3.13
- Netmiko
- GitHub Actions
- YAML
- JSON
- Ruff
- Linux / Ubuntu

## CI/CD Pipeline Architecture

```mermaid
flowchart LR
    A[Git Push / Pull Request] --> B[Test]
    B --> C[Package]
    C --> D[Deploy Demo]
    D --> E[Release Verification]
```

### Stage 1: Test

- Install Python dependencies
- Perform Ruff linting
- Validate Python syntax
- Validate JSON inventory

### Stage 2: Package

- Package the automation script
- Include device inventory and dependencies
- Upload the release artifact

### Stage 3: Deploy Demo

- Download the release artifact
- Install required dependencies
- Validate packaged files
- Verify Netmiko availability

## Repository Structure

```text
netmiko-ci-cd-demo/
├── .github/
│   └── workflows/
│       └── python-tests.yml
├── Network_Connect_CI.py
├── devices.json
├── requirements.txt
└── Readme.md
```

## Security Considerations

- No hardcoded credentials
- Environment-based authentication
- Sample device inventory
- GitHub-hosted runners
- Read-only repository permissions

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

Live-device deployment and Netmiko unit tests are outside the current public pipeline scope.

## Author

**Mojtaba Fayaz**

Principal Data Centre Engineer

Network Infrastructure | Cloud Networking |
Network Automation | DevOps
