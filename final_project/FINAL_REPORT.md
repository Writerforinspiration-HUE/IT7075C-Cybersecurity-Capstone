# IT7075C Applied AI for Cybersecurity
## Final Capstone Report: AI Security Analyst

**Student:** Brandi Hancock

### 1. Executive Summary

This capstone project demonstrates an AI-assisted cybersecurity analyst that combines LangGraph, Model Context Protocol (MCP), Docker, a local cybersecurity knowledge base, and the Qwen 2.5 14B language model through Ollama.

The project focuses on authorized security assessments, human oversight, evidence collection, and AI-assisted security reporting within a controlled laboratory environment.

### 2. Project Objectives

- Develop an AI-assisted cybersecurity analyst.
- Integrate cybersecurity tools through MCP.
- Implement human approval and authorized-target restrictions.
- Retrieve vulnerability information from a local knowledge base.
- Collect service connectivity evidence.
- Generate AI-assisted security reports.

### 3. System Architecture

The system uses Python and a Jupyter notebook as its primary interface. LangGraph manages authorization decisions, while the MCP server provides access to laboratory tools and vulnerability information. Docker provides an isolated environment containing the service target and OWASP Juice Shop web target.

Ollama runs the Qwen 2.5 14B model for AI-assisted report generation.

### 4. Implementation and Testing Results

| Component | Observed result |
|---|---|
| Docker laboratory | Containers running |
| MCP server | Connected successfully |
| LangGraph agent | Initialized successfully |
| Human approval | Tested successfully |
| Unauthorized target restriction | Blocked successfully |
| Service target port 80 | Reachable inside laboratory |
| Web target port 3000 | Reachable |
| CVE knowledge base | Retrieved successfully |
| Live evidence collection | Successful |
| Qwen report generation | Tested separately |

### 5. Security Controls

The analyst restricts service checks to authorized laboratory targets. Human approval is required before the analyst performs a service check through its approval-controlled workflow.

Testing demonstrated that an unauthorized target was rejected and that an authorized target without approval was blocked.

The vulnerable laboratory containers did not publish ports to the host during the initial verification.

### 6. Verified Evidence

The integrated LangGraph and MCP workflow produced the following result:

```
Target: 172.30.0.20
Safety decision: APPROVED

SERVICE CHECK RESULTS
172.30.0.20:3000 is reachable.

Captured evidence: 172.30.0.20:3000 is reachable.
```

This demonstrates successful authorized connectivity testing and evidence collection. Service reachability alone does not establish the presence of a vulnerability.

### 7. Challenges and Limitations

The project encountered Docker networking restrictions, MCP dependency compatibility issues, notebook execution-order errors, and Python variable-scope errors.

Connectivity was restored by running the MCP service within the Docker laboratory network. MCP compatibility issues were resolved, and the notebook successfully captured live service evidence.

The original host-based laboratory verification passed 6 of 15 checks. Subsequent container-based tests demonstrated connectivity to both laboratory targets, but full laboratory verification remains outstanding.

Automatic transfer of live evidence into the Qwen reporting workflow and a complete clean notebook execution remain areas for further validation.

### 8. Future Improvements

- Automatically incorporate live evidence into AI-generated reports.
- Expand authorized service and web security assessment capabilities.
- Improve vulnerability correlation and evidence validation.
- Improve reproducibility through documented dependency versions and container configuration.
- Complete end-to-end testing.

### 9. Conclusion

The capstone demonstrates the practical application of artificial intelligence to cybersecurity through controlled tool access, human oversight, knowledge retrieval, evidence collection, and AI-assisted reporting.

The implemented security controls and successful laboratory tests provide a foundation for further development of a responsible AI security analyst.
