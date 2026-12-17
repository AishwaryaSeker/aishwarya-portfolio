from fastapi import FastAPI, Request, HTTPException
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel, EmailStr
from datetime import datetime
import json
import os

app = FastAPI(title="Aishwarya S | MCA Portfolio API", version="1.0.0")

# Mount static files & templates
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

MESSAGES_FILE = "messages.json"

# Portfolio Data (Editable in one place)
PORTFOLIO_DATA = {
    "name": "Aishwarya S",
    "role": "MCA Student | Aspiring Software Developer",
    "college": "Shrimati Indira Gandhi College",
    "location": "Tiruchirappalli, Tamil Nadu, India",
    "email": "aishwarya.s@example.com",
    "phone": "+91 98765 43210",
    "languages": "English, Tamil",
    "bio": (
        "I'm a passionate MCA student at Shrimati Indira Gandhi College who loves coding, "
        "problem solving, and exploring modern technologies. I enjoy building clean, "
        "responsive applications that turn practical ideas into real-world solutions."
    ),
    "stats": [
        {"value": "4+", "label": "Projects Built", "icon": "folder", "color": "purple"},
        {"value": "2+", "label": "Years of Learning", "icon": "grad", "color": "cyan"},
        {"value": "5+", "label": "Certifications", "icon": "award", "color": "orange"},
        {"value": "10+", "label": "Technologies", "icon": "code", "color": "blue"},
    ],
    "skills": [
        {"name": "HTML5", "icon": "devicon-html5-plain colored"},
        {"name": "CSS3", "icon": "devicon-css3-plain colored"},
        {"name": "JavaScript", "icon": "devicon-javascript-plain colored"},
        {"name": "Python", "icon": "devicon-python-plain colored"},
        {"name": "FastAPI", "icon": "devicon-fastapi-plain colored"},
        {"name": "Java", "icon": "devicon-java-plain colored"},
        {"name": "MySQL", "icon": "devicon-mysql-plain colored"},
        {"name": "Git & GitHub", "icon": "devicon-github-original"},
        {"name": "React.js", "icon": "devicon-react-original colored"},
        {"name": "Figma", "icon": "devicon-figma-plain colored"},
    ],
    "projects": [
        {
            "title": "DACS - Credential System",
            "description": "A digital academic credential verification concept designed for secure student record sharing and validation.",
            "tags": ["Python", "FastAPI", "Blockchain"],
            "theme": "dark",
            "badge": "Featured",
            "github": "https://github.com/",
            "demo": "#"
        },
        {
            "title": "Student Attendance Tracker",
            "description": "A simple web application to record daily attendance, filter by class, and export monthly summary reports.",
            "tags": ["HTML", "CSS", "JavaScript"],
            "theme": "green",
            "badge": "Web App",
            "github": "https://github.com/",
            "demo": "#"
        },
        {
            "title": "Smart Expense Manager",
            "description": "Personal budget tracker for students to categorize daily spending with clean summary cards and charts.",
            "tags": ["Python", "MySQL", "CSS3"],
            "theme": "violet",
            "badge": "Full Stack",
            "github": "https://github.com/",
            "demo": "#"
        },
        {
            "title": "QuizPulse Interactive",
            "description": "An interactive multiple-choice quiz web app with instant score tracking, timer support, and answer review.",
            "tags": ["JavaScript", "FastAPI", "JSON"],
            "theme": "blue",
            "badge": "EdTech",
            "github": "https://github.com/",
            "demo": "#"
        }
    ],
    "achievements": [
        {
            "title": "Inter-College Coding Participant",
            "detail": "Actively participated in coding and quiz events organized by college departments.",
            "icon": "trophy",
            "color": "#f59e0b"
        },
        {
            "title": "Academic Project Presenter",
            "detail": "Presented technical seminars and group projects in the MCA department.",
            "icon": "presentation",
            "color": "#3b82f6"
        },
        {
            "title": "Continuous Learner",
            "detail": "Completed coursework and practice exercises in Python, Java, SQL, and Web Development.",
            "icon": "code",
            "color": "#8b5cf6"
        }
    ],
    "education": [
        {
            "degree": "Master of Computer Applications (MCA)",
            "school": "Shrimati Indira Gandhi College, Tiruchirappalli",
            "year": "2025 – Present | Pursuing"
        },
        {
            "degree": "Bachelor of Science in Computer Science",
            "school": "Tiruchirappalli, Tamil Nadu",
            "year": "2022 – 2025"
        },
        {
            "degree": "Higher Secondary (12th)",
            "school": "State Board, Tamil Nadu",
            "year": "Completed 2022"
        }
    ],
    "testimonials": [
        {
            "quote": "Aishwarya is a dedicated learner and a dependable team player who consistently delivers clean, thoughtful work.",
            "author": "Faculty Mentor",
            "role": "Department of Computer Applications"
        },
        {
            "quote": "Strong problem-solving mindset with a clear understanding of web fundamentals and structured code.",
            "author": "Project Teammate",
            "role": "MCA Peer Group, SIGC"
        }
    ],
    "articles": [
        {
            "title": "My Journey into Full Stack Development",
            "excerpt": "Sharing my learning path, challenges, and hands-on experience as an MCA student building real web apps.",
            "date": "2026",
            "tag": "Career"
        },
        {
            "title": "Top 5 JavaScript Concepts to Master",
            "excerpt": "Closures, Promises, Async/Await, DOM manipulation, and ES6 features explained simply for beginners.",
            "date": "2026",
            "tag": "JavaScript"
        },
        {
            "title": "Getting Started with FastAPI & Python",
            "excerpt": "Why FastAPI is a great lightweight backend choice for student portfolios, APIs, and college projects.",
            "date": "2026",
            "tag": "Python"
        }
    ]
}


class ContactMessage(BaseModel):
    name: str
    email: EmailStr
    subject: str
    message: str


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={"data": PORTFOLIO_DATA}
    )


@app.get("/api/portfolio")
async def get_portfolio():
    return PORTFOLIO_DATA


@app.get("/api/projects")
async def get_projects():
    return {"projects": PORTFOLIO_DATA["projects"]}


@app.post("/api/contact")
async def submit_contact(payload: ContactMessage):
    if not payload.name.strip() or not payload.message.strip():
        raise HTTPException(status_code=400, detail="Name and message are required.")

    entry = {
        "name": payload.name.strip(),
        "email": payload.email,
        "subject": payload.subject.strip(),
        "message": payload.message.strip(),
        "timestamp": datetime.now().isoformat(timespec="seconds")
    }

    messages = []
    if os.path.exists(MESSAGES_FILE):
        try:
            with open(MESSAGES_FILE, "r", encoding="utf-8") as f:
                messages = json.load(f)
        except json.JSONDecodeError:
            messages = []

    messages.append(entry)
    with open(MESSAGES_FILE, "w", encoding="utf-8") as f:
        json.dump(messages, f, indent=2)

    return JSONResponse(
        status_code=201,
        content={"status": "success", "message": "Thank you! Your message has been received."}
    )
