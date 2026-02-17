import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from ml.ml_service import analyze_review

from fastapi import FastAPI
from pydantic import BaseModel

from backend.issue_rules import ISSUE_RULES
from backend.ticket_store import create_ticket, get_all_tickets, resolve_ticket

from backend.db import cursor, db
from fastapi.middleware.cors import CORSMiddleware
from collections import Counter
from typing import List
from datetime import datetime, timedelta
app = FastAPI(title="Hotel Complaint Intelligence System")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ---------------- REQUEST SCHEMA ----------------

class ReviewInput(BaseModel):
    review: str

# ---------------- API ENDPOINT ----------------

@app.post("/analyze-review")
def analyze(review_input: ReviewInput):
    result = analyze_review(review_input.review)

    created_tickets = []

    # ------------------ HANDLE ISSUES ------------------
    for issue in result["issues"]:
        rule = ISSUE_RULES.get(issue["issue_type"], {})

        issue["department"] = rule.get("department", issue["department"])
        issue["actions"] = rule.get("actions", [])
        issue["sla_hours"] = rule.get("sla_hours", None)

        # Create ticket object (your existing logic)
        ticket = create_ticket(issue)

        # 🔹 INSERT INTO MYSQL
        cursor.execute(
            """
             INSERT INTO tickets (
                ticket_id,
                issue_text,
                issue_type,
                department,
                priority,
                status,
                confidence,
                sla_hours,
                created_at
            )
            VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s)
            """,
            (
                ticket["ticket_id"],
                ticket["issue_text"],
                ticket["issue_type"],
                ticket["department"],
                ticket["priority"],        # ENUM-safe
                "Open",  
               
                ticket["confidence"],
                issue["sla_hours"],
                datetime.now()
            )
        )
        db.commit()

        created_tickets.append(ticket)

    # ------------------ HANDLE APPRECIATIONS ------------------
    for app in result["appreciations"]:
        cursor.execute(
            """
            INSERT INTO appreciations (text, department, created_at)
            VALUES (%s,%s,%s)
            """,
            (
                app["text"],
                app["department"],
                datetime.now()
            )
        )
        db.commit()

    # ------------------ RESPONSE ------------------
    return {
        "issues": created_tickets,
        "appreciations": result["appreciations"]
    }



class BulkReviewInput(BaseModel):
    reviews: List[str]


@app.post("/analyze-review-bulk")
def analyze_bulk(input: BulkReviewInput):
    all_tickets = []
    all_appreciations = []

    for review_text in input.reviews:
        result = analyze_review(review_text)

        # -------- ISSUES --------
        for issue in result["issues"]:
            rule = ISSUE_RULES.get(issue["issue_type"], {})

            department = rule.get("department", issue["department"])
            actions = rule.get("actions", [])
            sla_hours = rule.get("sla_hours", 48)

            deadline = datetime.now() + timedelta(hours=sla_hours)

            ticket = create_ticket({
                **issue,
                "department": department,
                "actions": actions,
                "sla_hours": sla_hours
            })

            cursor.execute(
                """
                INSERT INTO tickets (
                    ticket_id,
                    issue_text,
                    issue_type,
                    department,
                    priority,
                    status,
                    confidence,
                    created_at,
                    deadline
                )
                VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s)
                """,
                (
                    ticket["ticket_id"],
                    ticket["issue_text"],
                    ticket["issue_type"],
                    department,
                    ticket["priority"],
                    "Open",
                    ticket["confidence"],
                    datetime.now(),
                    deadline
                )
            )

            all_tickets.append(ticket)

        # -------- APPRECIATIONS --------
        for app in result["appreciations"]:
            cursor.execute(
                """
                INSERT INTO appreciations (text, department, created_at)
                VALUES (%s,%s,%s)
                """,
                (app["text"], app["department"], datetime.now())
            )
            all_appreciations.append(app)

        db.commit()

    return {
        "tickets": all_tickets,
        "appreciations": all_appreciations
    }


# ---------------- Get all tickets ----------------
@app.get("/tickets")
def list_tickets(department: str = None):
    cursor = get_cursor()

    if department:
        cursor.execute("SELECT * FROM tickets WHERE department=%s", (department,))
    else:
        cursor.execute("SELECT * FROM tickets")

    rows = cursor.fetchall()
    cursor.close()

    # 🔒 Robust fallback
    for r in rows:
        r.setdefault("status", "Open")
        r.setdefault("assigned_to", None)
        r.setdefault("deadline", None)

    return rows




class AssignInput(BaseModel):
    department: str
    deadline: datetime


@app.put("/assign-ticket/{ticket_id}")
def assign_ticket(ticket_id: str, data: AssignInput):
    cursor = get_cursor()

    cursor.execute(
        """
        UPDATE tickets
        SET assigned_to=%s,
            deadline=%s,
            status='Assigned'
        WHERE ticket_id=%s
        """,
        (data.department, data.deadline, ticket_id)
    )
    db.commit()

    if cursor.rowcount == 0:
        cursor.close()
        return {"error": "Ticket not found"}

    cursor.execute(
        "SELECT * FROM tickets WHERE ticket_id=%s",
        (ticket_id,)
    )
    ticket = cursor.fetchone()
    cursor.close()

    return {"message": "Ticket assigned", "ticket": ticket}





# ---------------- Resolve a ticket ----------------
@app.put("/resolve-ticket/{ticket_id}")
def resolve_ticket(ticket_id: str):
    cursor = get_cursor()

    cursor.execute(
        """
        UPDATE tickets
        SET status=%s, resolved_on=%s
        WHERE ticket_id=%s
        """,
        ("Resolved", datetime.now(), ticket_id)
    )
    db.commit()

    cursor.execute(
        "SELECT * FROM tickets WHERE ticket_id=%s",
        (ticket_id,)
    )
    ticket = cursor.fetchone()
    cursor.close()

    return {"message": "Ticket resolved", "ticket": ticket}


def get_cursor():
    global db
    if not db.is_connected():
        db.reconnect(attempts=3, delay=2)
    return db.cursor(dictionary=True)

@app.get("/appreciations")
def get_appreciations():
    cursor = get_cursor()
    cursor.execute("SELECT * FROM appreciations ORDER BY created_at DESC")
    rows = cursor.fetchall()
    cursor.close()
    return rows


@app.get("/analytics")
def analytics():
    cursor = get_cursor()
    cursor.execute(
        """
        SELECT department, COUNT(*) as count
        FROM tickets
        GROUP BY department
        """
    )
    rows = cursor.fetchall()
    cursor.close()
    return rows



def log_history(ticket_id, action, user):
    cursor.execute(
        """
        INSERT INTO ticket_history (ticket_id, action, performed_by)
        VALUES (%s,%s,%s)
        """,
        (ticket_id, action, user)
    )
    db.commit()

# ---------------- HEALTH CHECK ----------------

@app.get("/")
def root():
    return {"status": "API is running"}
