# AutoStream AI Agent – Social-to-Lead Workflow

## Overview

This project implements a conversational AI agent for a fictional SaaS product called AutoStream. The agent is designed to simulate a real-world Social-to-Lead workflow by interacting with users, understanding their intent, answering product-related queries, and capturing potential leads.

## Problem Statement

The goal is to build an AI agent that:

* Understands user intent (greeting, pricing inquiry, high-intent)
* Answers queries using a knowledge base (RAG)
* Identifies high-intent users
* Captures lead information and triggers a backend action

## Features

### 1. Intent Detection

The agent classifies user input into:

* Greeting
* Product/Pricing Inquiry
* Feature/Policy Questions
* High-Intent Lead

### 2. RAG (Knowledge-Based Responses)

* Uses a local JSON file (`knowledge.json`)
* Retrieves pricing, features, and policy information
* Ensures accurate and consistent responses

### 3. Lead Capture (Tool Execution)

When high intent is detected:

* The agent collects:

  * Name
  * Email
  * Platform (YouTube/Instagram)
* Then simulates backend processing:

  * Lead captured successfully

### 4. Conversation Flow

The agent follows a structured workflow:

1. User greeting
2. Information request (pricing/features)
3. Intent shift to high-interest
4. Lead data collection
5. Lead capture confirmation

### 5. State Management

* Implemented using Streamlit session state
* Maintains conversation context across multiple turns

## Tech Stack

* Python
* Streamlit (UI)
* JSON (Knowledge Base for RAG)

## How to Run

1. Install dependencies:
   pip install -r requirements.txt

2. Run the application:
   streamlit run app.py

3. Open in browser:
   http://localhost:8501

## Architecture Explanation

This project uses a rule-based intent detection approach for simplicity and reliability. A local JSON file acts as a knowledge base to simulate Retrieval-Augmented Generation (RAG).

State management is handled using Streamlit’s session state, allowing the agent to retain context across multiple conversation turns.

When a user expresses high intent (e.g., wanting to subscribe), the system collects user details and triggers a lead capture function, simulating backend integration.

## WhatsApp Integration (Concept)

To deploy this system on WhatsApp:

* Use WhatsApp Business API
* Create a webhook server using Flask/FastAPI
* Receive incoming messages from users
* Process them using the chatbot logic
* Send responses back via WhatsApp API

## Demo

The demo showcases:

* Pricing query handling
* Feature and policy responses
* Intent detection
* High-intent identification
* Lead capture workflow
