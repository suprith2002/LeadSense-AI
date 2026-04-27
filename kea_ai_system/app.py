# import streamlit as st
# from services.lead_classifier import classify_lead
# from services.response_generator import generate_response
# from services.action_recommender import suggest_action
# from services.validator import validate_input
# import os
# import sys

# sys.path.append(os.path.dirname(os.path.abspath(__file__)))
# st.set_page_config(page_title="KeaBuilder AI Lead System")

# st.title("🤖 AI Lead Processing System")

# st.markdown("Simulating AI-powered lead handling inside KeaBuilder.")

# name = st.text_input("Full Name")
# email = st.text_input("Email")
# message = st.text_area("Lead Message")

# if st.button("Process Lead"):

#     is_valid, msg = validate_input(name, email, message)

#     if not is_valid:
#         st.error(msg)

#     else:
#         lead_type = classify_lead(message)
#         response = generate_response(name, lead_type, message)
#         action = suggest_action(lead_type)

#         st.success("Lead processed successfully!")

#         st.subheader("📊 Results")
#         st.write(f"**Lead Type:** {lead_type}")
#         st.write(f"**Next Action:** {action}")

#         st.subheader("💬 AI Response")
#         st.info(response)

from fastapi import FastAPI
from pydantic import BaseModel

from services.lead_classifier import classify_lead
from services.response_generator import generate_response
from services.action_recommender import suggest_action
from services.router import route_request

app = FastAPI()


# -----------------------------
# Request Schemas
# -----------------------------
class LeadRequest(BaseModel):
    name: str
    message: str


class ContentRequest(BaseModel):
    type: str
    prompt: str


# -----------------------------
# Root (for testing)
# -----------------------------
@app.get("/")
def home():
    return {"message": "KeaBuilder AI System is running"}


# -----------------------------
# Lead Processing API (Q1)
# -----------------------------
@app.post("/lead")
def process_lead(req: LeadRequest):
    try:
        lead_type = classify_lead(req.message)
        response = generate_response(req.name, lead_type)
        action = suggest_action(lead_type)

        return {
            "status": "success",
            "data": {
                "lead_type": lead_type,
                "response": response,
                "action": action
            }
        }

    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }


# -----------------------------
# Content Generation API (Q2)
# -----------------------------
@app.post("/generate")
def generate(req: ContentRequest):
    try:
        result = route_request(req.type, {"prompt": req.prompt})

        return {
            "status": "success",
            "data": result
        }

    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }