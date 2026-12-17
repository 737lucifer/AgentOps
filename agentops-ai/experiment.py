from app.agents.incident_classifier import classify_incident


incident = input("Enter incident: ")

result = classify_incident(incident)

print("\nClassification Result:\n")

print(result.model_dump_json(indent=4))

print("\nIndividual Fields:")

print("Service:", result.service)
print("Severity:", result.severity)
print("Category:", result.category)

print("Object Type:", type(result))

d ={
    "p1":"Escalate to on-call engineering team",
    "p2":"Assign to technical support team",
    "p3":"Create standard support ticket",
    "p4":"Add to improvement backlog"
}

print(d[result.severity.lower()])