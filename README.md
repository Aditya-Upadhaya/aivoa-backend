# AI-Powered Customer Complaint Management System

## Project Overview

The **AI-Powered Customer Complaint Management System** is a full-stack application designed for pharmaceutical companies to manage, analyze, and track customer complaints efficiently.

The system allows customers to submit complaints and track their status. Artificial Intelligence is integrated to automatically analyze complaints, classify them, determine risk level, generate summaries, check complaint completeness, and recommend CAPA (Corrective and Preventive Action).

The project uses **LangGraph** to orchestrate the AI workflow by connecting multiple AI processing steps into a structured pipeline.

---

# Features

## User Features

* User registration and login
* Submit pharmaceutical complaints
* Automatic complaint ID generation
* Track complaint status using complaint ID
* View complaint details

## Admin Features

* Secure admin authentication using JWT
* Admin dashboard to view complaints
* Monitor complaint status
* View AI-generated complaint analysis

## AI Features

* Complaint category classification
* Risk level assessment
* AI-generated complaint summary
* Complaint completeness checking
* CAPA recommendation generation

---

# Technology Stack

## Frontend

* React.js
* Tailwind CSS
* Axios

## Backend

* FastAPI
* Python
* SQLAlchemy

## Database

* PostgreSQL

## Authentication

* JWT Authentication

## Artificial Intelligence

* Groq LLM (Llama Model)
* LangGraph

---

# System Architecture

```
                 User
                  |
                  |
            React Frontend
                  |
                  |
            FastAPI Backend
                  |
                  |
          Complaint Management API
                  |
                  |
            LangGraph Workflow
                  |
        -----------------------
        |          |          |
        ↓          ↓          ↓
  Analyze Node  Completeness  CAPA Node
        |          |          |
        -----------------------
                  |
                  |
          PostgreSQL Database
```

---

# AI Workflow Using LangGraph

The AI workflow is divided into multiple nodes:

## 1. Analyze Node

Responsible for:

* Identifying complaint category
* Predicting risk level
* Generating complaint summary

Example output:

```
Category: Adverse Drug Reaction
Risk: High
Summary: Patient developed severe skin rash after medication use.
```

---

## 2. Completeness Node

Checks whether the complaint contains all required information.

It identifies missing details such as:

* Patient information
* Medicine details
* Reaction description
* Timeline information

---

## 3. CAPA Node

Generates corrective and preventive actions based on the complaint.

Example:

```
Corrective Action:
Investigate reported adverse reaction.

Preventive Action:
Review product safety monitoring procedures.
```

---

# Project Flow

```
Customer submits complaint

          ↓

FastAPI receives complaint

          ↓

LangGraph processes complaint

          ↓

AI generates:
- Category
- Risk
- Summary
- Completeness Status
- CAPA Recommendation

          ↓

Data stored in PostgreSQL

          ↓

Admin Dashboard displays results
```

---

# Installation and Setup

## Backend Setup

Clone the repository:

```bash
git clone <backend-repository-url>
```

Navigate to backend:

```bash
cd backend
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file:

```env
DATABASE_URL=your_postgresql_database_url
GROQ_API_KEY=your_groq_api_key
SECRET_KEY=your_secret_key
```

Run backend server:

```bash
uvicorn app.main:app --reload
```

Backend will run on:

```
http://localhost:8000
```

---

## Frontend Setup

Navigate to frontend folder:

```bash
cd frontend
```

Install packages:

```bash
npm install
```

Start React application:

```bash
npm run dev
```

Frontend will run on:

```
http://localhost:5173
```

---

# Database Design

The application uses PostgreSQL to store:

* User information
* Complaint details
* Complaint status
* AI-generated analysis
* CAPA recommendations

---

# Key Design Decisions

## Why FastAPI?

FastAPI provides:

* High performance
* Easy API development
* Automatic API documentation

## Why PostgreSQL?

PostgreSQL was selected because:

* Complaint systems require structured relational data
* Supports data consistency
* Provides reliable database management

## Why LangGraph?

LangGraph was used instead of a single LLM call because it allows:

* Multiple AI processing steps
* Controlled workflow execution
* Better AI pipeline management

## Why JWT Authentication?

JWT provides:

* Secure user authentication
* Token-based authorization
* Protection of user data

---

# Future Improvements

* Cloud deployment
* Email notifications for complaint updates
* Advanced analytics dashboard
* AI-based complaint priority prediction
* Role-based access control

---

# Author

Aditya Upadhaya

---

# Demo Flow

The demo covers:

1. User registration and login
2. Complaint submission
3. AI complaint analysis
4. LangGraph workflow execution
5. Admin dashboard
6. Complaint tracking
7. CAPA recommendation generation
