ISSUE_RULES = {
    "Noise & Room Environment Issues": {
        "department": "Facilities Management",
        "actions": [
            {"step": "Inspect room insulation", "priority": "High"},
            {"step": "Check window seals for noise leakage", "priority": "High"},
            {"step": "Provide earplugs to guest", "priority": "Medium"},
            {"step": "Reassign guest to quieter room", "priority": "High"},
            {"step": "Inspect HVAC system for noise", "priority": "Medium"},
            {"step": "Check furniture placement for vibrations", "priority": "Low"},
            {"step": "Schedule soundproofing maintenance", "priority": "Medium"},
            {"step": "Monitor noise levels with decibel meter", "priority": "Low"},
            {"step": "Log complaint in noise tracker", "priority": "Medium"},
            {"step": "Coordinate with engineering for permanent fix", "priority": "High"}
        ],
        "sla_hours": 24
    },

    "Staff Behavior Issues": {
        "department": "Front Office",
        "actions": [
            {"step": "Record staff feedback immediately", "priority": "High"},
            {"step": "Apologize to guest and assure resolution", "priority": "High"},
            {"step": "Escalate to duty manager", "priority": "High"},
            {"step": "Conduct service training session", "priority": "Medium"},
            {"step": "Review CCTV footage if applicable", "priority": "Medium"},
            {"step": "Log incident in HR system", "priority": "High"},
            {"step": "Assign mentor for staff improvement", "priority": "Medium"},
            {"step": "Monitor staff performance next shift", "priority": "Low"},
            {"step": "Reward positive behavior to encourage culture", "priority": "Low"},
            {"step": "Prepare incident report for management", "priority": "High"}
        ],
        "sla_hours": 24
    },

    "Water, Bathroom & Cleanliness Issues": {
        "department": "Housekeeping",
        "actions": [
            {"step": "Re-clean bathroom thoroughly", "priority": "High"},
            {"step": "Inspect plumbing & leakage", "priority": "High"},
            {"step": "Check water pressure & temperature", "priority": "Medium"},
            {"step": "Replace faulty fixtures", "priority": "Medium"},
            {"step": "Sanitize bathroom surfaces", "priority": "High"},
            {"step": "Update housekeeping checklist", "priority": "Low"},
            {"step": "Conduct random bathroom audits", "priority": "Low"},
            {"step": "Provide guest with alternative room if severe", "priority": "High"},
            {"step": "Log complaint in housekeeping system", "priority": "Medium"},
            {"step": "Schedule plumbing maintenance", "priority": "Medium"}
        ],
        "sla_hours": 24
    },

    "Food & Beverage Issues": {
        "department": "Food & Beverage",
        "actions": [
            {"step": "Check food temperature immediately", "priority": "High"},
            {"step": "Replace dish if unsatisfactory", "priority": "High"},
            {"step": "Review kitchen workflow", "priority": "Medium"},
            {"step": "Inspect food hygiene standards", "priority": "High"},
            {"step": "Audit ingredient freshness", "priority": "Medium"},
            {"step": "Train staff on plating & service", "priority": "Medium"},
            {"step": "Offer complimentary dish/drink", "priority": "Low"},
            {"step": "Log complaint in F&B tracker", "priority": "Medium"},
            {"step": "Conduct weekly food quality audits", "priority": "Low"},
            {"step": "Coordinate with chef for corrective measures", "priority": "High"}
        ],
        "sla_hours": 24
    },

    "Service & Process Delays": {
        "department": "Operations",
        "actions": [
            {"step": "Acknowledge guest delay immediately", "priority": "High"},
            {"step": "Provide estimated resolution time", "priority": "High"},
            {"step": "Escalate to duty manager if prolonged", "priority": "High"},
            {"step": "Check staff allocation", "priority": "Medium"},
            {"step": "Reassign tasks to available staff", "priority": "Medium"},
            {"step": "Offer complimentary refreshment", "priority": "Low"},
            {"step": "Log delay in operations tracker", "priority": "Medium"},
            {"step": "Review workflow bottlenecks", "priority": "Medium"},
            {"step": "Implement process improvement plan", "priority": "Low"},
            {"step": "Conduct weekly SLA compliance audit", "priority": "Low"}
        ],
        "sla_hours": 48
    },

    "Electrical / AC Failures": {
        "department": "Engineering",
        "actions": [
            {"step": "Check AC/electrical unit immediately", "priority": "High"},
            {"step": "Restart system", "priority": "High"},
            {"step": "Inspect wiring & connections", "priority": "High"},
            {"step": "Replace faulty components", "priority": "Medium"},
            {"step": "Provide guest with portable fan/heater", "priority": "Medium"},
            {"step": "Log complaint in engineering tracker", "priority": "Medium"},
            {"step": "Schedule preventive maintenance", "priority": "Low"},
            {"step": "Check voltage stability", "priority": "Medium"},
            {"step": "Escalate to external vendor if needed", "priority": "High"},
            {"step": "Offer room change if unresolved quickly", "priority": "High"}
        ],
        "sla_hours": 48
    },

    "TV & Electronics Issues": {
        "department": "IT Support",
        "actions": [
            {"step": "Restart TV & set-top box", "priority": "High"},
            {"step": "Check network connection", "priority": "High"},
            {"step": "Replace remote batteries", "priority": "Low"},
            {"step": "Inspect HDMI/cable connections", "priority": "Medium"},
            {"step": "Update TV firmware", "priority": "Medium"},
            {"step": "Provide guest with alternative device", "priority": "Low"},
            {"step": "Log complaint in IT tracker", "priority": "Medium"},
            {"step": "Escalate to vendor if hardware issue", "priority": "High"},
            {"step": "Conduct preventive electronics audit", "priority": "Low"},
            {"step": "Offer complimentary streaming service", "priority": "Low"}
        ],
        "sla_hours": 24
    },

    "Cooling & Temperature Issues": {
        "department": "Engineering",
        "actions": [
            {"step": "Check thermostat settings", "priority": "High"},
            {"step": "Inspect AC filters", "priority": "High"},
            {"step": "Check refrigerant levels", "priority": "Medium"},
            {"step": "Replace faulty thermostat", "priority": "Medium"},
            {"step": "Provide guest with portable cooling/heating device", "priority": "High"},
            {"step": "Log complaint in engineering tracker", "priority": "Medium"},
            {"step": "Schedule preventive AC maintenance", "priority": "Low"},
            {"step": "Check duct airflow", "priority": "Medium"},
            {"step": "Escalate to vendor if unresolved", "priority": "High"},
            {"step": "Offer room change if severe discomfort", "priority": "High"}
        ],
        "sla_hours": 24
    }
}
