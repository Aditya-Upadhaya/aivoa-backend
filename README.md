# AI-Powered Customer Complaint Management System

## Overview

This project is an AI-powered customer complaint management system designed for pharmaceutical companies to manage, analyze, and track customer complaints.

The system uses Artificial Intelligence to automatically classify complaints, assess risk, generate summaries, check complaint completeness, and recommend CAPA (Corrective and Preventive Action).

---

## Features

### User Features
- User registration and login
- Submit pharmaceutical complaints
- Generate unique complaint ID
- Track complaint status

### Admin Features
- Secure admin login using JWT authentication
- View all complaints
- Manage complaint information
- Monitor AI-generated analysis

### AI Features
- Complaint categorization
- Risk level prediction
- AI-generated complaint summary
- Completeness checking
- CAPA recommendation generation

---

## Technology Stack

### Frontend
- React.js
- Tailwind CSS

### Backend
- FastAPI
- Python

### Database
- PostgreSQL
- SQLAlchemy

### Authentication
- JWT Authentication

### AI
- Groq LLM
- LangGraph

---

## AI Workflow

Complaint Submitted

        |
        ↓

Analyze Node

- Category prediction
- Risk assessment
- Complaint summary

        |
        ↓

Completeness Node

- Checks missing information

        |
        ↓

CAPA Node

- Generates corrective and preventive action

        |
        ↓

Store Result in PostgreSQL

---

## Project Architecture

User
 |
React Frontend
 |
FastAPI Backend
 |
LangGraph AI Workflow
 |
PostgreSQL Database

---

## Backend Setup

Clone repository:

```bash
git clone <your-backend-repository-link>