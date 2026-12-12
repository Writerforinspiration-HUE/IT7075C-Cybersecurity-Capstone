# An AI Security Analyst for Your Own Lab

## Final Capstone Project

**Student:** Brandi Hancock  
**Course:** IT7075C - Applied Artificial Intelligence for Cybersecurity  
**Instructor:** Chengcheng Li  
**University:** University of Cincinnati  
**Semester:** Fall 2026  

## Project Overview

This capstone focuses on developing an AI-assisted security analyst for vulnerability identification, security assessment, and evidence-based reporting within an authorized laboratory environment.

## Project Objectives

- Develop Python-based security scanning tools.
- Integrate tools using Model Context Protocol (MCP).
- Apply Retrieval-Augmented Generation (RAG).
- Implement LangGraph agent orchestration.
- Compare chain, retrieval, and agent-based approaches.
- Compare locally hosted and API-based language models.
- Enforce security guardrails and human approval.

## Laboratory Environment

| Target | IP Address |
|---|---|
| Metasploitable 2 | 172.30.0.10 |
| OWASP Juice Shop | 172.30.0.20:3000 |

The supplied Docker configuration defines a private, isolated laboratory network.

## Lab Setup

From the lab directory on the authorized lab host:

```bash
docker compose up -d
python verify_lab.py
```

## Security and Ethical Requirements

- Scan only authorized laboratory targets.
- Enforce an exact-address allowlist.
- Require typed APPROVE before agent-directed scanning.
- Reject unauthorized targets before network contact.
- Do not execute exploits.
- Protect API keys and sensitive information.
- Verify AI-generated security findings against evidence.

## Project Status

The project documentation describes the intended architecture and security requirements. Implementation status and verified experimental results are documented separately as available.

## AI Assistance Disclosure

ChatGPT assisted with technical guidance, project organization, and documentation drafting. Experimental results and implementation claims require independent verification.

## Author

Brandi Hancock  
University of Cincinnati  
Fall 2026
