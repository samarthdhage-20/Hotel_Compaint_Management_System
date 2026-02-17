from datetime import datetime
import uuid

TICKETS = []

def create_ticket(issue):
    ticket = {
        "ticket_id": str(uuid.uuid4())[:8],
        "issue_text": issue["issue_text"],
        "issue_type": issue["issue_type"],
        "department": issue["department"],
        "priority": issue["priority"],
        "confidence": issue["confidence"],
        "actions": issue.get("actions", []),
        "sla_hours": issue.get("sla_hours"),
        "status": "Open",
        "created_at": datetime.now().isoformat(),
        "resolved_at": None
    }

    TICKETS.append(ticket)
    return ticket


def get_all_tickets():
    return TICKETS


def resolve_ticket(ticket_id):
    for t in TICKETS:
        if t["ticket_id"] == ticket_id:
            t["status"] = "Resolved"
            t["resolved_at"] = datetime.now().isoformat()
            return t
    return None
