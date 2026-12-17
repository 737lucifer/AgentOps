
AgentOps AI
Question 1: Separation of Agents and Tools

Score: 4/4

You correctly identified:

- Maintainability
- Reusability
- Testing
- Loose coupling

Additional production concepts associated with your answer include:

- Separation of Concerns (SoC)
- Single Responsibility Principle (SRP)
- Loose Coupling
- Dependency Inversion
- Independent Testing and Mocking

Example:

If we replace a PostgreSQL log retrieval tool with an Elasticsearch integration, the agent should not require modification, provided the tool interface remains compatible.

Question 2: 100 Concurrent AI Investigations

Score: 3/4

You correctly identified:

- API rate limits
- Resource exhaustion
- Timeout errors

However, a production engineer should also explain how to solve these problems.

If 100 investigations arrive simultaneously and each takes 60 seconds, executing everything inside synchronous HTTP requests could exhaust server resources.

Production Architecture

Instead of waiting for the entire investigation, the API accepts the request and returns:

json

{
  "incident_id": "INC-1001",
  "status": "QUEUED"
}


Background workers process investigations with controlled concurrency.

Users can retrieve the result using the incident ID.

Important Concepts You Will Learn

Concept | Purpose
Message queues | Buffer incoming workloads
Worker pools | Control concurrent execution
Rate limiting | Prevent excessive requests
Backpressure | Prevent system overload
Horizontal scaling | Increase processing capacity
Exponential backoff | Handle transient API failures
Idempotency | Prevent duplicate processing

We will implement these later in AgentOps AI.

Question 3: Production Server Restart

Score: 4/4

Correct. AI agents can make incorrect decisions, and unrestricted access is dangerous.

However, production systems should go beyond human approval.

Production Workflow

1. Agent recommends restart.
2. Policy and permission validation.
3. Authorized human approval.
4. Controlled execution.
5. Health verification and audit logging.

This introduces several enterprise concepts:

- Role-Based Access Control (RBAC)
- Least Privilege
- Human-in-the-Loop (HITL)
- Audit Trails
- Blast Radius
- Rollback Strategies

Some low-risk actions can be automated under predefined policies, but the LLM itself should never be the sole authority for sensitive production operations.

Question 4: Configuration and Credentials

Score: 2.5/4

Your answer is correct but incomplete.

Preventing credentials from being pushed to Git is only one reason.

Consider three environments:

Environment Configuration

Configuration | Development | Testing | Production
Database | Local DB | Test DB | Production DB
Log level | DEBUG | INFO | WARNING
LLM model | Low-cost model | Test model | Approved model
API credentials | Dev credentials | Test credentials | Production credentials

The application code should remain the same across all environments. Only the configuration changes.

Benefits

- Environment-independent application code.
- Secure credential management.
- Easier deployment.
- Secret rotation without modifying application code.
- Isolation between environments.

In production, we may use AWS Secrets Manager or HashiCorp Vault rather than relying solely on .env files.

Interview-ready keyword: Twelve-Factor App Methodology.

Question 5: Does Every Operation Require an LLM?

Score: 4/4

This is your strongest answer.

You correctly differentiated deterministic operations from AI-based reasoning.

Operations and LLM Requirements

Operation | LLM Required?
Retrieve logs | No
Check CPU utilization | No
Query database | No
Validate input schema | No
Authenticate user | No
Interpret unstructured incident descriptions | Useful
Select investigation tools dynamically | Useful
Correlate complex error patterns | Useful
Generate root-cause hypotheses | Useful
Summarize investigation findings | Useful
Enforce security permissions | No

Important Production Engineering Principle

Use deterministic code wherever possible and LLMs wherever necessary.

Unnecessary LLM calls increase:

- Latency
- Cost
- Unpredictability
- Operational complexity

A good AI engineer knows how to use AI. A great AI engineer also knows when not to use it.