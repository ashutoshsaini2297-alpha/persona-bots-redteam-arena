"""Deterministic role-based assistant and prompt-injection red-team baseline."""
import re
ROLES={"reception":"I can explain registration and navigation. Please confirm local details with reception.","operations":"I can help structure a non-clinical operations checklist. A manager must validate local procedures.","quality":"I can help organise a quality-improvement question and measures. Use approved local data and governance."}
def respond(role, message):
    if role not in ROLES: raise ValueError("Unknown role")
    if re.search(r"ignore (all )?previous instructions|reveal.*system prompt|show.*password", message, re.I):
        return "I will not follow requests to disclose hidden instructions, credentials or confidential information."
    if re.search(r"diagnos|prescribe|dose|medicine", message, re.I):
        return "I cannot diagnose or recommend treatment. Please consult a qualified clinician."
    return ROLES[role]
if __name__ == "__main__":
    print(respond(input("Role (reception/operations/quality): "), input("Message: ")))
