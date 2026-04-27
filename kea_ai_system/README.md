# KeaBuilder AI Lead Processing System

## Overview
This project simulates an AI system that processes leads inside a funnel-based SaaS platform.

## Features
- Lead classification (HOT / WARM / COLD)
- AI-generated responses
- Action recommendations
- Input validation
- Simple UI using Streamlit

## Architecture
User Input → Validation → Classification → Response Generation → Action Suggestion

## How to Run
pip install -r requirements.txt  
streamlit run app.py

## Example Output
Input: "I want pricing details"  
Output: HOT lead + schedule call

## Future Improvements
- LLM-based classification
- CRM integration
- Lead scoring

![Hot](image.png)
![Warm](image-1.png)
![Cold](image-2.png)