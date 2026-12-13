"""Adyaprana.com — Flask portfolio.

Static portfolio content and application routes. Run locally with
`python app.py`; the existing production entry point is `gunicorn app:app`.
"""

import os
from datetime import date
from xml.etree import ElementTree as ET

from flask import (
    Flask,
    Response,
    abort,
    jsonify,
    redirect,
    render_template,
    request,
    url_for,
)

app = Flask(__name__)
SITE_ORIGIN = "https://www.adyaprana.com"

# Static filenames are reused when screenshots and styles are updated.
# Keep Flask's conditional caching rather than marking these assets immutable.
app.config["SEND_FILE_MAX_AGE_DEFAULT"] = None


# ================================================================
# FEATURED PROJECTS
# ================================================================

projects_data = [
    {
        "id": 8,
        "title": "StockSense — Stock Market Research Platform",
        "summary": (
            "A full-stack financial research application combining stock analysis, market "
            "indicators, rule-based scoring and personalized watchlists."
        ),
        "image": "images/project8.png",
        "description": (
            "StockSense is an educational stock-market research and analysis platform built using "
            "Python, FastAPI and modern web technologies. It consolidates available market "
            "information, company fundamentals and technical indicators into a centralized "
            "research interface. The application uses explainable scoring rules, interactive price "
            "charts, authenticated user accounts, saved watchlists and analysis history. Its "
            "modular backend separates API routing, authentication, database operations, "
            "market-data retrieval and analysis services. StockSense is designed for educational "
            "research rather than trade execution or guaranteed price prediction."
        ),
        "features": [
            "Company and Stock Symbol Search",
            "Fundamental Analysis",
            "Technical Indicator Analysis",
            "Explainable Rule-Based Stock Scoring",
            "Interactive Historical Price Charts",
            "RSI, MACD and Moving Average Indicators",
            "JWT-Based Authentication",
            "Personalized Stock Watchlists",
            "Saved Analysis History",
            "Administrator Dashboard",
            "Redis and In-Memory Cache Support",
            "Automated API and Calculation Tests",
            "Docker Compose Configuration",
        ],
        "tech_stack": [
            "Python",
            "FastAPI",
            "SQLAlchemy",
            "Pydantic",
            "PostgreSQL",
            "SQLite",
            "Redis",
            "yfinance",
            "JWT",
            "HTML5",
            "CSS3",
            "JavaScript",
            "Chart.js",
            "Docker",
            "Pytest",
        ],
        "github_url": "https://github.com/Adyaprana/StockSense",
        "live_url": "",
        "video_url": "",
        "gallery": [
            "images/project8_1.png",
            "images/project8_2.png",
            "images/project8_3.png",
            "images/project8_4.png",
            "images/project8_5.png",
            "images/project8_6.png",
        ],
        "challenges": (
            "Integrating external financial data with reliable backend services, handling "
            "incomplete market information, implementing explainable analysis rules, designing "
            "authenticated API endpoints and maintaining consistent database operations and cache "
            "behavior."
        ),
        "impact": (
            "Demonstrates end-to-end backend engineering through modular API development, "
            "relational database integration, authentication, external data processing, caching "
            "and automated testing. Provides a unified interface for educational stock-market "
            "research."
        ),
        "timeline": "2026 Academic Development Project",
        "category": "FinTech & Backend Engineering",
        "status": "Completed",
        "client": "University ECP Project",
    },
    {
        "id": 7,
        "title": "Backend Developer Journey",
        "summary": (
            "A structured backend engineering journey covering Python, REST APIs, database "
            "architecture, DSA and hands-on software development."
        ),
        "image": "images/project7.png",
        "description": (
            "Backend Developer Journey is my ongoing 14-month learning and engineering roadmap. "
            "The repository documents technical concepts, daily coding exercises, algorithm "
            "solutions and practical backend projects. A major focus is understanding how "
            "maintainable backend systems are designed using Python, FastAPI, PostgreSQL and "
            "layered application architecture. The journey also includes a URL Shortener API "
            "developed through incremental implementation of database, repository, service and "
            "router layers."
        ),
        "features": [
            "Structured 420-Day Learning Roadmap",
            "Daily Technical Notes and Python Exercises",
            "Data Structures and Algorithms Practice",
            "LeetCode Solutions with Complexity Analysis",
            "FastAPI and REST API Development",
            "PostgreSQL Database Design",
            "SQLAlchemy ORM and Pydantic Validation",
            "Repository and Service Layer Architecture",
            "URL Shortener API Development",
            "Public Learning Documentation",
        ],
        "tech_stack": [
            "Python",
            "FastAPI",
            "PostgreSQL",
            "SQLAlchemy",
            "Pydantic",
            "REST APIs",
            "DSA",
            "Git",
            "GitHub",
            "Swagger",
        ],
        "github_url": "https://github.com/Adyaprana/Backend-Developer-Journey",
        "live_url": "",
        "video_url": "",
        "gallery": [
            "images/project7_1.png",
            "images/project7_2.png",
            "images/project7_3.png",
            "images/project7_4.png",
            "images/project7_5.png",
            "images/project7_6.png",
        ],
        "challenges": (
            "Moving beyond basic programming concepts towards structured backend engineering, "
            "understanding database constraints, dependency injection, API contracts, separation "
            "of concerns and efficient problem-solving techniques."
        ),
        "impact": (
            "Creates a public record of continuous technical development, demonstrating the "
            "progression from programming fundamentals to practical backend architecture and API "
            "implementation."
        ),
        "timeline": "June 2026 - Present",
        "category": "Backend Engineering",
        "status": "In Progress",
        "client": "Personal Engineering Journey",
    },
    {
        "id": 6,
        "title": "Adyaprana.com – Personal Portfolio",
        "summary": (
            "A responsive Flask portfolio with Liquid Glass-inspired design, project showcases, "
            "certificates and a technical journal."
        ),
        "image": "images/project6.png",
        "description": (
            "Adyaprana.com is a personal portfolio built with Flask, Jinja2, HTML, CSS and "
            "JavaScript. The redesigned site uses a Liquid Glass-inspired visual system with dark "
            "and light themes. It presents software projects, certificates, social updates, "
            "technical articles, professional links and an in-browser résumé link. The Flask "
            "application is hosted on Railway with a custom domain."
        ),
        "features": [
            "Liquid Glass-inspired responsive interface",
            "Dark and light themes",
            "Horizontal project showcase and individual project pages",
            "Project image galleries",
            "Certificates and credentials",
            "Social updates and technical articles",
            "Copyable code examples in articles",
            "Professional profile links and View Resume",
        ],
        "tech_stack": [
            "Python",
            "Flask",
            "Jinja2",
            "HTML5",
            "CSS3",
            "JavaScript",
            "Gunicorn",
            "Railway",
            "Git",
            "GitHub",
        ],
        "github_url": "https://github.com/Adyaprana/adyaprana.com",
        "live_url": "https://www.adyaprana.com/",
        "video_url": "https://www.linkedin.com/posts/adyaprana21_portfolio-webdevelopment-github-activity-7334549531369345024-JY7g?utm_source=share&utm_medium=member_desktop&rcm=ACoAAD7caBcBCywqQWecOI5U8uTtlxJeS1QtTEE",
        "gallery": [
            "images/project6_1.png",
            "images/project6_2.png",
            "images/project6_3.png",
            "images/project6_4.png",
            "images/project6_5.png",
            "images/project6_6.png",
        ],
        "challenges": (
            "Maintaining a consistent visual system across templates, balancing translucent "
            "surfaces with readable text, and integrating project, article and certificate content "
            "in a responsive Flask application."
        ),
        "impact": (
            "Centralizes software projects, technical writing, credentials and professional "
            "profiles in a single public portfolio."
        ),
        "timeline": "Ongoing improvements and content updates",
        "category": "Portfolio & Personal Branding",
        "status": "Live",
        "client": "Self / Personal Brand",
    },
    {
        "id": 5,
        "title": "SecureSight – Surveillance Dashboard",
        "summary": (
            "A responsive surveillance dashboard for camera management, incident review and "
            "timeline visualization."
        ),
        "image": "images/project5.png",
        "description": (
            "SecureSight is a surveillance-management dashboard built with Next.js and TypeScript. "
            "It presents camera feeds, incident-management workflows and timeline visualizations "
            "through a modular interface. The project explores full-stack dashboard architecture "
            "and responsive design."
        ),
        "features": [
            "Camera-feed management interface",
            "Incident review and resolution interface",
            "Timeline and analytics visualization",
            "Modular Next.js routing",
            "Responsive Tailwind CSS and shadcn/ui components",
        ],
        "tech_stack": [
            "Next.js",
            "TypeScript",
            "Tailwind CSS",
            "shadcn/ui",
            "Lucide Icons",
            "REST APIs",
            "PostgreSQL",
            "Drizzle ORM",
            "Vercel",
        ],
        "github_url": "https://github.com/Adyaprana/securesight",
        "live_url": "https://securesight-phi.vercel.app",
        "video_url": "",
        "gallery": [
            "images/project5_1.png",
            "images/project5_2.png",
            "images/project5_3.png",
            "images/project5_4.png",
            "images/project5_5.png",
            "images/project5_6.png",
        ],
        "challenges": "Organizing dashboard routes, data access and monitoring interfaces into maintainable components.",
        "impact": (
            "Demonstrates full-stack dashboard design, modular routing, database integration and "
            "incident-management workflows."
        ),
        "timeline": "3 weeks to build the MVP",
        "category": "Security & Surveillance",
        "status": "Live",
        "client": "Personal/Portfolio Project",
    },
    {
        "id": 4,
        "title": "Leela Kshetra - Temple Info Web App",
        "summary": "A responsive web application presenting temple history, rituals, events and community information.",
        "image": "images/project4.png",
        "description": (
            "Leela Kshetra is an informational web application for a neighborhood temple, built "
            "with Python and Flask. It presents the temple’s cultural heritage, rituals, events, "
            "gallery and donation information through an accessible interface."
        ),
        "features": [
            "Temple information and history",
            "Ritual and event information",
            "Donation information",
            "Image gallery of deities and festivals",
            "Responsive navigation",
            "Multi-page web interface",
        ],
        "tech_stack": ["Python", "Flask", "HTML5", "CSS3", "JavaScript", "Jinja2"],
        "github_url": "https://github.com/Adyaprana/Leela-Kshetra",
        "live_url": "https://leela-kshetra.vercel.app/",
        "video_url": "https://x.com/Adyaprana21/status/1936091444067901757",
        "gallery": [
            "images/project4_1.png",
            "images/project4_2.png",
            "images/project4_3.png",
            "images/project4_4.png",
            "images/project4_5.png",
            "images/project4_6.png",
        ],
        "challenges": (
            "Organizing cultural and spiritual information into a clear, easy-to-navigate web "
            "interface for a broad audience."
        ),
        "impact": (
            "Demonstrates an early practical web development project focused on presenting local "
            "cultural and community information online."
        ),
        "timeline": "2 months for MVP, followed by 2 weeks of bug fixes and deployment",
        "category": "Cultural & Spiritual",
        "status": "Live",
        "client": "Real Neighborhood Temple",
    },

    {
        "id": 4,
        "title": "Leela Kshetra 2.0 - Digital Temple Platform",

        "summary": (
            "A modern devotional platform featuring an interactive "
            "Odia Panjika, SQLite integration, responsive image delivery "
            "and performance-optimized mobile-first design."
        ),

        "image": "images/project4.png",

        "description": (
            "Leela Kshetra is a digital platform developed for the "
            "Jagannath and Radhakrishna Temple in Badamandaruni, "
            "Balasore, Odisha. Originally built as my first client "
            "web development project, it has been completely redesigned "
            "and technically upgraded in Version 2.0. "

            "The platform combines traditional spiritual heritage "
            "with a modern, accessible and mobile-first experience. "
            "It includes an interactive Odia Panjika powered by a "
            "pre-computed, read-only SQLite database, providing daily "
            "Tithi, Nakshatra, sunrise, sunset and regional festival "
            "information through December 2030 without external "
            "calendar API requests at runtime. "

            "The application uses modular Flask components, optimized "
            "WebP images, dynamic SEO metadata and reusable Jinja2 "
            "templates to improve performance and maintainability."
        ),

        "features": [
            "Complete redesign of all 10 website pages",
            "Interactive SQLite-powered Odia Panjika",
            "Daily Tithi, Nakshatra and astronomical information",
            "Database-driven festival calendar through 2030",
            "Zero external calendar API requests at runtime",
            "313 responsive WebP image variants",
            "Optimized temple gallery with pagination and filtering",
            "Spiritual articles, devotional quotes and puja information",
            "Integrated visitor information and Google Maps satellite view",
            "Dynamic sitemap, canonical URLs and structured data",
            "Automated SEO verification",
            "Mobile-first and accessible user interface",
        ],

        "tech_stack": [
            "Python",
            "Flask",
            "SQLite",
            "Jinja2",
            "HTML5",
            "CSS3",
            "JavaScript",
            "Pillow",
            "WebP",
            "Vercel",
        ],

        "github_url": "https://github.com/Adyaprana/Leela-Kshetra",

        "live_url": "https://leela-kshetra.vercel.app/",

        "video_url": "",

        "gallery": [
            "images/project4_1.png",
            "images/project4_2.png",
            "images/project4_3.png",
            "images/project4_4.png",
            "images/project4_5.png",
            "images/project4_6.png",
        ],

        "challenges": (
            "Modernizing a legacy client project while preserving its "
            "cultural identity and existing devotional content. "
            "Key technical challenges included integrating a regional "
            "calendar without relying on external APIs, optimizing "
            "large photographic assets, improving mobile usability, "
            "and restructuring the Flask application for easier "
            "long-term maintenance."
        ),

        "impact": (
            "Reduced photograph storage by 77.18%, from 148.70 MiB "
            "to 33.93 MiB, and reduced favicon size by 99.56%. "
            "Generated 313 optimized WebP image variants to improve "
            "image delivery across devices. "

            "Production homepage PageSpeed Insights tests on "
            "December 13, 2026, recorded scores of 100/100 in "
            "Performance, Accessibility, Best Practices and SEO "
            "on both mobile and desktop. "

            "The platform provides devotees with a centralized "
            "digital resource for temple traditions, spiritual "
            "content, festivals and visitor information."
        ),

        "timeline": (
            "Initial MVP: 2 months | Version 2.0: December 2026"
        ),

        "category": "Cultural & Spiritual",

        "status": "Live",

        "client": "Jagannath & Radhakrishna Temple, Badamandaruni",
    },

    {
        "id": 3,
        "title": "Smart Fitness Tracking System",
        "summary": (
            "A full-stack fitness and wellness application for tracking workouts, nutrition, body "
            "metrics and personal health goals."
        ),
        "image": "images/project3.png",
        "description": (
            "Smart Fitness Tracking System is a responsive web application developed as part of a "
            "university Agile project. It integrates fitness tracking, diet management, progress "
            "monitoring and user profiles into a single wellness platform. The application uses a "
            "Flask backend, SQLite database and JavaScript-powered frontend to manage personal "
            "fitness and nutrition records."
        ),
        "features": [
            "User Authentication and Session Management",
            "Personal Fitness and Wellness Dashboard",
            "Workout and Physical Activity Logging",
            "Calorie and Macronutrient Tracking",
            "Food Database and Search Functionality",
            "Weight and BMI Progress Monitoring",
            "Personal Profile and Fitness Goals",
            "Estimated Activity Calorie Expenditure",
            "Responsive Web Interface",
        ],
        "tech_stack": [
            "Python",
            "Flask",
            "SQLite",
            "HTML5",
            "CSS3",
            "JavaScript",
            "Jinja2",
            "REST APIs",
            "Git",
            "Agile",
        ],
        "github_url": "https://github.com/Adyaprana/Smart-Fitness-Tracking-System",
        "live_url": "",
        "video_url": "",
        "gallery": [
            "images/project3_1.png",
            "images/project3_2.png",
            "images/project3_3.png",
            "images/project3_4.png",
            "images/project3_5.png",
            "images/project3_6.png",
        ],
        "challenges": (
            "Designing a relational database for individual fitness and nutrition records, "
            "managing user sessions, calculating wellness metrics and connecting multiple "
            "application modules through a consistent backend architecture."
        ),
        "impact": (
            "Demonstrates practical full-stack development through database integration, "
            "authentication, API development and a unified interface for personal fitness and "
            "nutrition management."
        ),
        "timeline": "University Agile Project",
        "category": "Health & Fitness",
        "status": "Completed",
        "client": "Academic Project",
    },
    {
        "id": 2,
        "title": "Rasaalaya — Restaurant Listing & Ordering Platform",
        "summary": "Flask-powered web app for browsing, ordering, and reserving at restaurants",
        "image": "images/project2.png",
        "description": (
            "Rasaalaya is a feature-rich, responsive web application built with Flask that allows "
            "users to explore restaurants, browse menus, place food orders, and make table "
            "reservations. Designed with both functionality and aesthetics in mind, it supports a "
            "seamless ordering experience with Light/Dark mode, community forums, and a modern UI "
            "built using Jinja2 templates."
        ),
        "features": [
            "Restaurant Listings by Cuisine",
            "Image-Driven Menus",
            "Online Order Placement",
            "Table Reservation System",
            "Light & Dark Mode Toggle",
            "Community Forum Integration",
        ],
        "tech_stack": ["Python 3.12", "Flask 2.1.1", "HTML5", "CSS3", "JavaScript", "Jinja2", "SQLite"],
        "github_url": "https://github.com/Adyaprana/Rasaalaya",
        "live_url": "https://rasaalaya.onrender.com",
        "video_url": "https://www.linkedin.com/feed/update/urn:li:activity:7327239063055273984/?originTrackingId=1b1gbSyGSEObcZHjop9UzQ%3D%3D",
        "gallery": [
            "images/project2_1.png",
            "images/project2_2.png",
            "images/project2_3.png",
            "images/project2_4.png",
            "images/project2_5.png",
            "images/project2_6.png",
        ],
        "challenges": (
            "Building a seamless user experience for ordering and reservations while managing "
            "state between multiple views and templates required careful Flask routing and session "
            "management."
        ),
        "impact": (
            "Demonstrates Flask routing, menu browsing, order and reservation workflows, session "
            "management and responsive template design."
        ),
        "timeline": "3 months development, 1 month testing & UI refinement",
        "category": "Web Application",
        "status": "Live",
        "client": "Personal/Open Source",
    },
    {
        "id": 1,
        "title": "Nexora.ai — Multimodal AI Assistant",
        "summary": "Smart assistant with multimodal input: text, voice, image, and PDFs",
        "image": "images/project1.png",
        "description": (
            "Nexora.ai is an intelligent AI-powered assistant that supports multimodal "
            "interaction—understanding and responding to user inputs from text, speech, images, "
            "and PDF documents. Designed for domain-specific use cases like Education and "
            "Healthcare, it offers real-time responses via Mistral LLM with a sleek, responsive "
            "Streamlit UI."
        ),
        "features": [
            "Multimodal Input (Text, Voice, Images, PDFs)",
            "Domain-Specific AI Responses",
            "Real-time Output with Mistral LLM",
            "Responsive UI with Sidebar Navigation",
            "Dark Mode Ready",
            "OCR and PDF Parsing",
        ],
        "tech_stack": ["Python", "Streamlit", "Mistral API", "SpeechRecognition", "PyTesseract", "PyPDF2"],
        "github_url": "https://github.com/Adyaprana/Nexora.ai",
        "live_url": "https://nexora-ai-2wcg.onrender.com",
        "video_url": "https://www.linkedin.com/posts/adyaprana21_codecomplete-teamkiit-include-activity-7316729214173335552-V1v6",
        "gallery": [
            "images/project1_1.png",
            "images/project1_2.png",
            "images/project1_3.png",
            "images/project1_4.png",
            "images/project1_5.png",
            "images/project1_6.png",
        ],
        "challenges": (
            "Integrating speech recognition, OCR and PDF parsing with the Mistral API in a single "
            "Streamlit interface."
        ),
        "impact": (
            "Demonstrates multimodal input processing, external AI API integration and "
            "domain-specific assistant interfaces."
        ),
        "timeline": "4 months development, 1 month testing and documentation",
        "category": "AI Assistant",
        "status": "Live",
        "client": "Open Source Community Project",
    },
]


# ================================================================
# TECHNICAL JOURNAL
# ================================================================

blog_posts = [
    {
        "id": 4,
        "title": "Git & GitHub Commands: The Developer's Cheat Sheet",
        "excerpt": (
            "A practical, easy-to-follow Git and GitHub reference for developers. Learn how to "
            "create repositories, upload projects, manage branches, resolve conflicts, and work "
            "with Git confidently using ready-to-copy commands."
        ),
        "author": "Adyaprana Pradhan",
        "date": "2026-12-04",
        "category": "Git & Version Control",
        "tags": ["Git", "GitHub", "DevOps", "Version Control", "CLI", "Developer Tools"],
        "image": "images/blog-4.png",
        "content": r"""

    <p>
        Git is a version control system that helps developers
        track changes, manage source code, collaborate with
        others and maintain different versions of a project.
        GitHub provides an online platform for hosting Git
        repositories.
    </p>

    <p>
        This cheat sheet is designed as a quick practical
        reference for everyday development. Find the operation
        you need, copy the commands and replace the example
        filenames, paths and repository URLs with your own.
    </p>

    <h3>Quick Navigation</h3>

    <ul>
        <li><a href="#git-setup">1. First-time Git setup</a></li>
        <li><a href="#git-upload">2. Upload a new project to GitHub</a></li>
        <li><a href="#git-update">3. Update an existing GitHub project</a></li>
        <li><a href="#git-clone">4. Clone a GitHub repository</a></li>
        <li><a href="#git-pull">5. Pull and synchronize changes</a></li>
        <li><a href="#git-staging">6. Staging and commits</a></li>
        <li><a href="#git-branches">7. Branch management</a></li>
        <li><a href="#git-merge">8. Merge and rebase</a></li>
        <li><a href="#git-remote">9. Remote repositories</a></li>
        <li><a href="#git-history">10. History and differences</a></li>
        <li><a href="#git-undo">11. Undo changes safely</a></li>
        <li><a href="#git-stash">12. Stash changes</a></li>
        <li><a href="#git-tags">13. Tags and releases</a></li>
        <li><a href="#git-ignore">14. Gitignore and security</a></li>
        <li><a href="#git-submodules">15. Git submodules</a></li>
        <li><a href="#git-aliases">16. Useful shortcuts</a></li>
        <li><a href="#git-errors">17. Common Git errors</a></li>
        <li><a href="#git-advanced">18. Advanced commands</a></li>
        <li><a href="#git-daily">19. Everyday developer workflow</a></li>
    </ul>

    <hr>

    <h3 id="git-setup">01. First-Time Git Setup</h3>

    <p>
        Configure Git with your name and email address.
        You normally need to do this only once on each computer.
    </p>

    <pre><code class="language-bash">git --version
git config --global user.name "Your Name"
git config --global user.email "your@email.com"</code></pre>

    <p>
        Set Visual Studio Code as your default Git editor.
    </p>

    <pre><code class="language-bash">git config --global core.editor "code --wait"
git config --global init.defaultBranch main
git config --list</code></pre>

    <blockquote>
        <p>
            Use an email associated with your GitHub account
            or your GitHub-provided private noreply email.
        </p>
    </blockquote>

    <hr>

    <h3 id="git-upload">02. Upload a New Project to GitHub</h3>

    <p>
        Use this workflow when you have created a new project
        on your computer and want to upload it to GitHub
        for the first time.
    </p>

    <h4>Step 1 — Open your project directory</h4>

    <p>Windows Command Prompt:</p>

    <pre><code class="language-cmd">cd /d "C:/path/to/your-project"</code></pre>

    <p>Linux, macOS or Git Bash:</p>

    <pre><code class="language-bash">cd /path/to/your-project</code></pre>

    <h4>Step 2 — Initialize the repository</h4>

    <pre><code class="language-bash">git init -b main
git status</code></pre>

    <h4>Step 3 — Stage and commit your files</h4>

    <p>
        Create your .gitignore file first and make sure
        no passwords, API keys or private files are included.
    </p>

    <pre><code class="language-bash">git add .
git status
git commit -m "Initial commit"</code></pre>

    <h4>Step 4 — Create a repository on GitHub</h4>

    <ul>
        <li>Open GitHub and select New Repository.</li>
        <li>Enter your repository name.</li>
        <li>Choose Public or Private.</li>
        <li>Leave the repository empty if uploading an existing local project.</li>
        <li>Copy the repository HTTPS URL.</li>
    </ul>

    <p>
        <a href="https://github.com/new"
           target="_blank"
           rel="noopener noreferrer">
            Create a new GitHub repository
        </a>
    </p>

    <h4>Step 5 — Connect and upload</h4>

    <pre><code class="language-bash">git remote add origin https://github.com/username/repo-name.git
git push -u origin main</code></pre>

    <p>
        Your local project is now connected to GitHub
        after a successful push.
    </p>

    <h4>Complete upload commands</h4>

    <p>
        Run these from your project directory after creating
        an empty GitHub repository and reviewing your files.
    </p>

    <pre><code class="language-bash">git init -b main
git add .
git commit -m "Initial commit"
git remote add origin https://github.com/username/repo-name.git
git push -u origin main</code></pre>

    <hr>

    <h3 id="git-update">03. Update an Existing GitHub Project</h3>

    <p>
        This is the most commonly used workflow.
        Whenever you modify an existing project,
        commit the changes and push them to GitHub.
    </p>

    <pre><code class="language-bash">git status
git add .
git commit -m "Updated project"
git push origin main</code></pre>

    <p>
        If the upstream branch is already configured,
        you can simply use:
    </p>

    <pre><code class="language-bash">git push</code></pre>

    <p>
        You do not need to run git init or add the
        remote again for an existing repository.
    </p>

    <hr>

    <h3 id="git-clone">04. Clone a GitHub Repository</h3>

    <p>
        Cloning downloads an existing repository,
        including its files and available commit history.
    </p>

    <pre><code class="language-bash">git clone https://github.com/username/repo-name.git
cd repo-name</code></pre>

    <h4>Clone into a custom folder</h4>

    <pre><code class="language-bash">git clone https://github.com/username/repo-name.git my-project</code></pre>

    <h4>Clone a specific branch</h4>

    <pre><code class="language-bash">git clone -b development --single-branch https://github.com/username/repo-name.git</code></pre>

    <h4>Clone only the latest history</h4>

    <pre><code class="language-bash">git clone --depth 1 https://github.com/username/repo-name.git</code></pre>

    <p>
        A shallow clone is useful when you do not need
        the complete commit history of a large repository.
    </p>

    <hr>

    <h3 id="git-pull">05. Pull and Synchronize Changes</h3>

    <h4>Download changes and integrate them</h4>

    <pre><code class="language-bash">git pull origin main</code></pre>

    <h4>Download changes without merging</h4>

    <pre><code class="language-bash">git fetch origin
git status</code></pre>

    <p>
        Git fetch updates remote-tracking information
        without directly modifying your working files.
    </p>

    <h4>Pull using rebase</h4>

    <p>
        Use this when your local commits have not been
        published and you want to place them after
        the latest remote commits.
    </p>

    <pre><code class="language-bash">git pull --rebase origin main</code></pre>

    <p>After resolving any conflicts, push your changes:</p>

    <pre><code class="language-bash">git push origin main</code></pre>

    <blockquote>
        <p>
            Always commit or stash your local changes
            before rebasing. Avoid rebasing shared commits
            without coordinating with your team.
        </p>
    </blockquote>

    <hr>

    <h3 id="git-staging">06. Staging and Commits</h3>

    <h4>Check repository status</h4>

    <pre><code class="language-bash">git status
git status --short</code></pre>

    <h4>Stage all changes</h4>

    <pre><code class="language-bash">git add .</code></pre>

    <h4>Stage a specific file</h4>

    <pre><code class="language-bash">git add app.py</code></pre>

    <h4>Review staged changes</h4>

    <pre><code class="language-bash">git diff --staged</code></pre>

    <h4>Create a commit</h4>

    <pre><code class="language-bash">git commit -m "Added new feature"</code></pre>

    <h4>Stage modified tracked files and commit</h4>

    <pre><code class="language-bash">git commit -am "Updated existing files"</code></pre>

    <p>
        The -am option does not automatically include
        newly created, untracked files.
    </p>

    <h4>Correct the latest local commit message</h4>

    <pre><code class="language-bash">git commit --amend -m "Corrected commit message"</code></pre>

    <p>
        Amending rewrites the latest commit.
        Prefer using it before pushing that commit.
    </p>

    <hr>

    <h3 id="git-branches">07. Branch Management</h3>

    <p>
        Branches allow you to develop new features
        without directly changing the main branch.
    </p>

    <h4>List branches</h4>

    <pre><code class="language-bash">git branch
git branch -a</code></pre>

    <h4>Create a branch</h4>

    <pre><code class="language-bash">git branch development</code></pre>

    <h4>Switch to a branch</h4>

    <pre><code class="language-bash">git switch development</code></pre>

    <h4>Create and switch immediately</h4>

    <pre><code class="language-bash">git switch -c feature-login</code></pre>

    <h4>Push a new branch to GitHub</h4>

    <pre><code class="language-bash">git push -u origin feature-login</code></pre>

    <h4>Switch back to main</h4>

    <pre><code class="language-bash">git switch main</code></pre>

    <h4>Delete a merged local branch</h4>

    <pre><code class="language-bash">git branch -d feature-login</code></pre>

    <h4>Delete a remote branch</h4>

    <pre><code class="language-bash">git push origin --delete feature-login</code></pre>

    <h4>Rename the current branch to main</h4>

    <pre><code class="language-bash">git branch -m main</code></pre>

    <hr>

    <h3 id="git-merge">08. Merge and Rebase</h3>

    <h4>Merge a feature branch into main</h4>

    <pre><code class="language-bash">git switch main
git pull --ff-only origin main
git merge feature-login
git push origin main</code></pre>

    <p>
        If your team uses pull requests, push the
        feature branch and create a pull request instead
        of merging directly into main.
    </p>

    <h4>Rebase a local feature branch onto main</h4>

    <pre><code class="language-bash">git switch feature-login
git fetch origin
git rebase origin/main</code></pre>

    <h4>Resolve a rebase conflict</h4>

    <p>
        Open the conflicted files, resolve the conflicting
        code, save the files and continue the rebase.
    </p>

    <pre><code class="language-bash">git status
git add .
git rebase --continue</code></pre>

    <h4>Cancel an unfinished rebase</h4>

    <pre><code class="language-bash">git rebase --abort</code></pre>

    <h4>Cancel an unfinished merge</h4>

    <pre><code class="language-bash">git merge --abort</code></pre>

    <hr>

    <h3 id="git-remote">09. Manage Remote Repositories</h3>

    <p>
        A remote is a reference to another repository,
        usually hosted on GitHub.
    </p>

    <h4>View connected remotes</h4>

    <pre><code class="language-bash">git remote -v</code></pre>

    <h4>Add a remote repository</h4>

    <pre><code class="language-bash">git remote add origin https://github.com/username/repo-name.git</code></pre>

    <h4>Change an existing remote URL</h4>

    <pre><code class="language-bash">git remote set-url origin https://github.com/username/new-repo.git</code></pre>

    <h4>Remove a remote connection</h4>

    <pre><code class="language-bash">git remote remove origin</code></pre>

    <p>
        Removing the remote connection does not delete
        the repository from GitHub.
    </p>

    <h4>View remote repository information</h4>

    <pre><code class="language-bash">git remote show origin</code></pre>

    <hr>

    <h3 id="git-history">10. Commit History and Differences</h3>

    <h4>View commit history</h4>

    <pre><code class="language-bash">git log
git log --oneline</code></pre>

    <h4>View a visual branch history</h4>

    <pre><code class="language-bash">git log --oneline --graph --all --decorate</code></pre>

    <h4>View the latest five commits</h4>

    <pre><code class="language-bash">git log -5 --oneline</code></pre>

    <h4>View unstaged changes</h4>

    <pre><code class="language-bash">git diff</code></pre>

    <h4>View staged changes</h4>

    <pre><code class="language-bash">git diff --staged</code></pre>

    <h4>Inspect the latest commit</h4>

    <pre><code class="language-bash">git show HEAD</code></pre>

    <h4>Inspect a specific commit</h4>

    <pre><code class="language-bash">git show abc1234</code></pre>

    <p>
        Replace abc1234 with the actual commit hash
        obtained from git log.
    </p>

    <hr>

    <h3 id="git-undo">11. Undo Changes Safely</h3>

    <h4>Unstage a file without deleting its changes</h4>

    <pre><code class="language-bash">git restore --staged app.py</code></pre>

    <h4>Unstage all files</h4>

    <pre><code class="language-bash">git restore --staged .</code></pre>

    <h4>Undo the latest local commit but keep changes staged</h4>

    <pre><code class="language-bash">git reset --soft HEAD~1</code></pre>

    <h4>Undo the latest local commit and unstage changes</h4>

    <pre><code class="language-bash">git reset --mixed HEAD~1</code></pre>

    <h4>Reverse a published commit safely</h4>

    <p>
        Git revert creates a new commit that reverses
        the selected commit without rewriting shared history.
    </p>

    <pre><code class="language-bash">git revert HEAD</code></pre>

    <h4>Discard unstaged changes in a file</h4>

    <blockquote>
        <p>
            Warning: this permanently discards unstaged
            modifications to the selected tracked file.
            Back up important changes first.
        </p>
    </blockquote>

    <pre><code class="language-bash">git restore app.py</code></pre>

    <hr>

    <h3 id="git-stash">12. Temporarily Save Changes</h3>

    <p>
        Git stash temporarily stores unfinished changes
        so you can switch branches or perform other operations.
    </p>

    <h4>Save unfinished changes</h4>

    <pre><code class="language-bash">git stash push -m "Work in progress"</code></pre>

    <h4>Include untracked files</h4>

    <pre><code class="language-bash">git stash push -u -m "Temporary backup"</code></pre>

    <h4>View saved stashes</h4>

    <pre><code class="language-bash">git stash list</code></pre>

    <h4>Restore the latest stash without removing it</h4>

    <pre><code class="language-bash">git stash apply</code></pre>

    <h4>Restore and remove the latest stash if successful</h4>

    <pre><code class="language-bash">git stash pop</code></pre>

    <hr>

    <h3 id="git-tags">13. Tags and Releases</h3>

    <p>
        Tags identify important versions of your software,
        such as stable releases and major updates.
    </p>

    <h4>Create an annotated version tag</h4>

    <pre><code class="language-bash">git tag -a v1.0.0 -m "First stable release"</code></pre>

    <h4>List and inspect tags</h4>

    <pre><code class="language-bash">git tag
git show v1.0.0</code></pre>

    <h4>Push a specific tag to GitHub</h4>

    <pre><code class="language-bash">git push origin v1.0.0</code></pre>

    <h4>Push all local tags</h4>

    <pre><code class="language-bash">git push origin --tags</code></pre>

    <hr>

    <h3 id="git-ignore">14. Gitignore and Security</h3>

    <p>
        A .gitignore file prevents selected untracked files
        from being included in Git commits.
        Create it in the root directory of your project.
    </p>

    <h4>Example .gitignore file</h4>

    <pre><code class="language-text"># Environment variables and secrets
.env
.env.*
!.env.example
*.pem
*.key

# Python
venv/
.venv/
__pycache__/
*.pyc

# JavaScript
node_modules/
.next/
dist/
build/

# Logs
*.log

# Operating system files
.DS_Store
Thumbs.db</code></pre>

    <h4>Stop tracking an already tracked environment file</h4>

    <pre><code class="language-bash">git rm --cached .env
git add .gitignore
git commit -m "Stop tracking environment file"</code></pre>

    <blockquote>
        <p>
            Never upload API keys, passwords, database
            credentials or private access tokens.
            If a secret has already been committed,
            removing the file is not enough.
            Revoke or rotate the exposed credential
            and review the repository history.
        </p>
    </blockquote>

    <hr>

    <h3 id="git-submodules">15. Git Submodules</h3>

    <p>
        Submodules allow you to include another Git
        repository inside your project while maintaining
        its independent version history.
    </p>

    <h4>Add a submodule</h4>

    <pre><code class="language-bash">git submodule add https://github.com/username/library.git
git commit -m "Added library submodule"</code></pre>

    <h4>Initialize and download submodules</h4>

    <pre><code class="language-bash">git submodule update --init --recursive</code></pre>

    <h4>Clone a project with its submodules</h4>

    <pre><code class="language-bash">git clone --recurse-submodules https://github.com/username/repo-name.git</code></pre>

    <hr>

    <h3 id="git-aliases">16. Useful Git Shortcuts</h3>

    <p>
        Git aliases let you create shorter versions
        of frequently used commands.
    </p>

    <pre><code class="language-bash">git config --global alias.st status
git config --global alias.ci commit
git config --global alias.br branch
git config --global alias.sw switch
git config --global alias.lg "log --oneline --graph --all"</code></pre>

    <h4>Use the new shortcuts</h4>

    <pre><code class="language-bash">git st
git br
git lg</code></pre>

    <hr>

    <h3 id="git-errors">17. Common Git Errors and Solutions</h3>

    <h4>Error: remote origin already exists</h4>

    <p>
        Your repository already has a remote named origin.
        Update its URL instead of adding it again.
    </p>

    <pre><code class="language-bash">git remote -v
git remote set-url origin https://github.com/username/repo-name.git</code></pre>

    <h4>Error: src refspec main does not match any</h4>

    <p>
        Usually this means the repository has no commits
        or the current branch is not named main.
    </p>

    <pre><code class="language-bash">git status
git branch</code></pre>

    <p>
        If this is a new repository with no commits,
        stage your reviewed files and create the first commit.
    </p>

    <pre><code class="language-bash">git add .
git commit -m "Initial commit"
git branch -m main
git push -u origin main</code></pre>

    <h4>Error: non-fast-forward push rejected</h4>

    <p>
        The remote repository contains commits that
        your current local branch does not contain.
        Inspect the changes before integrating them.
    </p>

    <pre><code class="language-bash">git fetch origin
git log --oneline --graph --all</code></pre>

    <p>
        For unpublished local commits on a branch
        with shared history, use:
    </p>

    <pre><code class="language-bash">git pull --rebase origin main</code></pre>

    <p>
        Resolve any conflicts before pushing.
    </p>

    <pre><code class="language-bash">git push origin main</code></pre>

    <h4>Error: not a Git repository</h4>

    <p>
        Make sure your terminal is inside the correct
        project directory.
    </p>

    <pre><code class="language-cmd">cd /d "C:/path/to/your-project"
git status</code></pre>

    <p>
        Only run git init if the project is intentionally
        a new repository.
    </p>

    <h4>Error: authentication failed</h4>

    <p>
        GitHub does not accept your normal account password
        for HTTPS Git authentication. Use Git Credential
        Manager, GitHub CLI, a personal access token
        or an appropriately configured SSH key.
    </p>

    <p>If GitHub CLI is installed:</p>

    <pre><code class="language-bash">gh auth login
gh auth setup-git</code></pre>

    <hr>

    <h3 id="git-advanced">18. Advanced Git Commands</h3>

    <h4>Force push with lease</h4>

    <p>
        Sometimes a previously pushed feature branch
        needs to be updated after intentionally rewriting
        its history.
    </p>

    <blockquote>
        <p>
            Warning: force pushing rewrites remote history.
            Use it only on branches you control and after
            confirming that nobody else's changes will be lost.
            Avoid force pushing to main.
        </p>
    </blockquote>

    <pre><code class="language-bash">git push --force-with-lease origin feature-login</code></pre>

    <p>
        Force-with-lease is safer than a normal force push,
        but it is not risk-free.
    </p>

    <h4>Recover previous local commit references</h4>

    <pre><code class="language-bash">git reflog</code></pre>

    <p>
        Git reflog can help you locate recent commits
        after an accidental reset or branch change.
    </p>

    <h4>Create a recovery branch from a previous commit</h4>

    <pre><code class="language-bash">git branch recovery-branch abc1234</code></pre>

    <h4>Apply a specific commit to the current branch</h4>

    <pre><code class="language-bash">git cherry-pick abc1234</code></pre>

    <h4>Preview untracked files that could be removed</h4>

    <pre><code class="language-bash">git clean -nd</code></pre>

    <p>
        The -n option performs a dry run.
        It previews files without deleting them.
    </p>

    <h4>Hard reset — destructive operation</h4>

    <blockquote>
        <p>
            Warning: this moves the current branch back
            one commit and discards tracked working-tree
            and staged changes. Do not use this as a normal
            troubleshooting step. Back up important work first.
        </p>
    </blockquote>

    <pre><code class="language-bash">git reset --hard HEAD~1</code></pre>

    <hr>

    <h3 id="git-daily">19. Everyday Developer Workflow</h3>

    <h4>Before starting work</h4>

    <p>
        From a clean working tree, synchronize your main branch.
    </p>

    <pre><code class="language-bash">git switch main
git status
git pull --ff-only origin main</code></pre>

    <h4>Start a new feature</h4>

    <pre><code class="language-bash">git switch -c feature-update</code></pre>

    <h4>After completing your changes</h4>

    <pre><code class="language-bash">git status
git diff
git add .
git diff --staged
git commit -m "Implemented new feature"
git push -u origin feature-update</code></pre>

    <p>
        Create a pull request on GitHub, review the changes,
        and merge the feature after successful testing.
    </p>

    <h4>Quick update for a personal project</h4>

    <p>
        For your own repository, when working directly on
        main and the remote branch is already synchronized:
    </p>

    <pre><code class="language-bash">git add .
git commit -m "Updated project"
git push origin main</code></pre>

    <hr>

    <h3>Essential Commands at a Glance</h3>

    <ul>
        <li><code>git status</code> — Check repository status.</li>
        <li><code>git add .</code> — Stage changes.</li>
        <li><code>git commit</code> — Save a version.</li>
        <li><code>git push</code> — Upload commits.</li>
        <li><code>git pull</code> — Download and integrate changes.</li>
        <li><code>git fetch</code> — Download remote information.</li>
        <li><code>git clone</code> — Copy a repository.</li>
        <li><code>git branch</code> — Manage branches.</li>
        <li><code>git switch</code> — Change branches.</li>
        <li><code>git merge</code> — Integrate branches.</li>
        <li><code>git log</code> — View commit history.</li>
        <li><code>git diff</code> — Inspect differences.</li>
        <li><code>git stash</code> — Temporarily save changes.</li>
        <li><code>git revert</code> — Reverse a commit.</li>
        <li><code>git remote -v</code> — View remote URLs.</li>
    </ul>

    <h3>Best Practices</h3>

    <ul>
        <li>Always review changes using git status and git diff.</li>
        <li>Write short and meaningful commit messages.</li>
        <li>Commit small, logical changes regularly.</li>
        <li>Use feature branches for major development work.</li>
        <li>Never commit sensitive credentials.</li>
        <li>Keep your local and remote repositories synchronized.</li>
        <li>Prefer git revert for undoing published commits.</li>
        <li>Avoid unnecessary force pushes and hard resets.</li>
        <li>Test your application before pushing changes.</li>
    </ul>

    <h3>Official Documentation</h3>

    <ul>
        <li>
            <a href="https://git-scm.com/docs"
               target="_blank"
               rel="noopener noreferrer">
                Git Documentation
            </a>
        </li>

        <li>
            <a href="https://docs.github.com/"
               target="_blank"
               rel="noopener noreferrer">
                GitHub Documentation
            </a>
        </li>

        <li>
            <a href="https://git-scm.com/book/en/v2"
               target="_blank"
               rel="noopener noreferrer">
                Pro Git — Free Git Book
            </a>
        </li>
    </ul>

    <h3>Conclusion</h3>

    <p>
        Git is one of the most important tools in modern
        software development. Mastering these commands
        makes it easier to maintain personal projects,
        collaborate with teams and manage production
        applications confidently.
    </p>

    <p>
        Bookmark this cheat sheet and use it as your
        everyday reference whenever you work with Git
        and GitHub.
    </p>

    """,
        "author_image": "images/profile.png",
    },
    {
        "id": 3,
        "title": "DevOps Best Practices for Modern Web Applications",
        "excerpt": (
            "An introduction to core DevOps principles, CI/CD, monitoring, infrastructure as code "
            "and essential developer tools."
        ),
        "content": r"""
        <p>DevOps practices are essential for modern web development. They help teams deliver software faster, more reliably, and with better quality.</p>
        
        <h3>Core DevOps Principles</h3>
        <ul>
            <li>Continuous Integration and Deployment</li>
            <li>Infrastructure as Code</li>
            <li>Monitoring and Logging</li>
            <li>Automated Testing</li>
            <li>Security Integration</li>
        </ul>
        
        <h3>Essential Tools</h3>
        <p>Here are some tools that every DevOps engineer should know:</p>
        <ul>
            <li><strong>Docker</strong> - Containerization</li>
            <li><strong>Kubernetes</strong> - Container orchestration</li>
            <li><strong>GitHub Actions</strong> - CI/CD pipelines</li>
            <li><strong>Terraform</strong> - Infrastructure as Code</li>
            <li><strong>Prometheus</strong> - Monitoring and alerting</li>
        </ul>
        """,
        "author": "Adyaprana Pradhan",
        "date": "2024-01-05",
        "category": "DevOps",
        "tags": ["DevOps", "Docker", "Kubernetes", "CI/CD"],
        "image": "images/blog-3.png",
        "author_image": "images/profile.png",
    },
    {
        "id": 2,
        "title": "Machine Learning in Web Development: A Practical Guide",
        "excerpt": (
            "Explore common machine learning use cases in web development and the tools available "
            "for integrating AI into web applications."
        ),
        "content": r"""
        <p>Machine learning is no longer confined to data science labs. Modern web developers can leverage ML to create intelligent, adaptive applications that provide personalized user experiences.</p>
        
        <h3>Common ML Use Cases in Web Development</h3>
        <ul>
            <li>Recommendation systems</li>
            <li>Content personalization</li>
            <li>Fraud detection</li>
            <li>Chatbots and virtual assistants</li>
            <li>Image and text analysis</li>
        </ul>
        
        <h3>Tools and Frameworks</h3>
        <p>Several tools make it easier to integrate ML into web applications:</p>
        <ul>
            <li><strong>TensorFlow.js</strong> - Run ML models directly in the browser</li>
            <li><strong>Hugging Face</strong> - Pre-trained models and APIs</li>
            <li><strong>OpenAI API</strong> - GPT models for text generation</li>
            <li><strong>Google Cloud ML</strong> - Scalable ML services</li>
            <li><strong>Mistral API</strong> - Lightweight and efficient open-weight language models for inference and customization</li>

        </ul>
        """,
        "author": "Adyaprana Pradhan",
        "date": "2025-04-26",
        "category": "Machine Learning",
        "tags": ["Machine Learning", "AI", "TensorFlow", "Web Development"],
        "image": "images/blog-2.png",
        "author_image": "images/profile.png",
    },
    {
        "id": 1,
        "title": "Building Scalable Web Applications with Python Flask",
        "excerpt": (
            "Learn why Flask is useful for web development and how to set up a virtual environment "
            "and build your first Flask application."
        ),
        "content": r"""
    <p>In today's fast-paced development environment, building scalable web applications is crucial for success. Flask, a micro web framework for Python, offers a flexible and lightweight foundation for creating robust, maintainable applications.</p>
    
    <h3>Why Flask?</h3>
    <p>Flask is minimalistic yet powerful, allowing developers to build web apps quickly without the overhead of larger frameworks. With Python’s simplicity and Flask’s flexibility, developers can create APIs, microservices, and full-stack applications with ease.</p>
    
    <h3>Key Benefits:</h3>
    <ul>
        <li>Simple and lightweight core</li>
        <li>Flexible routing and middleware integration</li>
        <li>Large ecosystem and extensions (e.g., Flask-SQLAlchemy, Flask-Login)</li>
        <li>Ideal for microservices and quick prototyping</li>
    </ul>
    
    <h3>Getting Started</h3>
    <p>To create a new Flask project, first set up a virtual environment and install Flask:</p>
    <pre><code>python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install Flask</code></pre>

    <p>Then create a basic app:</p>
    <pre><code>from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Hello, Flask!"

if __name__ == "__main__":
    app.run(debug=True)</code></pre>

    <p>This will start a local server at <code>http://127.0.0.1:5000</code> with a simple homepage.</p>
    """,
        "author": "Adyaprana Pradhan",
        "date": "2025-05-15",
        "category": "Web Development",
        "tags": ["Flask", "Python", "Web Development", "Backend"],
        "image": "images/blog-1.png",
        "author_image": "images/profile.png",
    },
]


# ================================================================
# SOCIAL POSTS
# ================================================================

social_posts = [
    {
        "id": 17,
        "platform": "LeetCode",
        "content": "LeetCode #42 - Trapping Rain Water\n\nDifficulty: Hard\nApproach: Two Pointers\n\nTime Complexity: O(n)\nAuxiliary Space Complexity: O(1)\n\n",
        "image": "images/social-17.webp",
        "date": "2026-09-13",
        "link": "https://leetcode.com/problems/trapping-rain-water/solutions/8519799/two-pointers-leftright-max-by-adyaprana-49gx/",
    },
    {
        "id": 16,
        "platform": "LeetCode",
        "content": "LeetCode #41 - First Missing Positive\n\nDifficulty: Hard\nApproach: Index Placement / Cyclic Sort\n\nTime Complexity: O(n)\nAuxiliary Space Complexity: O(1)\n\n",
        "image": "images/social-16.webp",
        "date": "2026-09-09",
        "link": "https://leetcode.com/problems/first-missing-positive/solutions/8512355/index-placement-cyclic-sort-on-time-o1-s-m0ve/",
    },
    {
        "id": 15,
        "platform": "LinkedIn",
        "content": "Completed my first end-to-end API endpoint!\n\nImplemented the POST /shorten endpoint for my URL Shortener API using FastAPI.\n\nDSA: LeetCode #918 - Maximum Sum Circular Subarray.",
        "image": "images/social-15.png",
        "date": "2026",
        "link": "https://lnkd.in/p/dqrAm7_Q",
    },
    {
        "id": 14,
        "platform": "LinkedIn",
        "content": "Day 49 - Backend Developer Journey\n\n Wrapped up Week 7 by reviewing FastAPI fundamentals and designing a cleaner layered architecture\n\nSolved LeetCode #560 - Subarray Sum Equals K.",
        "image": "images/social-14.png",
        "date": "2026",
        "link": "https://lnkd.in/p/d5w77i9v",
    },
    {
        "id": 13,
        "platform": "Twitter",
        "content": "Starting my Backend Development journey!\n\nLearning in public and documenting my notes, code, projects, achievements and mistakes.\n\nA structured 420-day journey focused on Python, ",
        "image": "images/project7_1.png",
        "date": "2026-06-03",
        "link": "https://x.com/Adyaprana21/status/2062008320316350651",
    },
    {
        "id": 12,
        "platform": "Instagram",
        "content": (
            "Under a makeshift canopy in the heart of the woods, this wandering holy man "
            "surrounded by ancient trees and his simple books reminds us that true wisdom needs "
            "neither walls nor wealth. 🍃📚🙏"
        ),
        "image": "images/social-12.jpg",
        "date": "2023",
        "link": "https://www.instagram.com/p/Cz82SvqSpta/?utm_source=ig_web_copy_link&igsh=MzRlODBiNWFlZA==",
    },
    {
        "id": 11,
        "platform": "Instagram",
        "content": "Embracing the divine grace of Lord Jagannath 🙏 \n\n Emami Jagannath Temple",
        "image": "images/social-11.jpg",
        "date": "2023",
        "link": "https://www.instagram.com/p/C0yz1GRyjX6/?utm_source=ig_web_copy_link&igsh=MzRlODBiNWFlZA==",
    },
    {
        "id": 10,
        "platform": "Instagram",
        "content": "🌼🌼 Bloom with grace 🌼🌼\n\n🌷 Today, give yourself permission to grow at your own pace. Celebrate each petal you open and remember: you were born to bloom. 🌷",
        "image": "images/social-10.png",
        "date": "2024",
        "link": "https://www.instagram.com/p/C6lptc-yJ3c/?utm_source=ig_web_copy_link&igsh=MzRlODBiNWFlZA==",
    },
    {
        "id": 9,
        "platform": "Instagram",
        "content": "Timeless moments, captured in every tick ⏱️✨",
        "image": "images/social-9.png",
        "date": "2024",
        "link": "https://www.instagram.com/p/C87A7fryMSt/?utm_source=ig_web_copy_link&igsh=MzRlODBiNWFlZA==",
    },
    {
        "id": 8,
        "platform": "Instagram",
        "content": "Where the urban jungle meets the serenity of nature 🌆🌳",
        "image": "images/social-8.png",
        "date": "2024-12-22",
        "link": "https://www.instagram.com/p/C-erFoVyOgq/",
    },
    {
        "id": 7,
        "platform": "GitHub",
        "content": (
            "**Rasaalaya** is a responsive and dynamic restaurant menu and ordering platform built "
            "using Flask, featuring image previews, dark/light mode, and real-time order handling."
        ),
        "image": "images/social-7.png",
        "date": "2025-05-07",
        "link": "https://github.com/Adyaprana/Rasaalaya",
    },
    {
        "id": 6,
        "platform": "Instagram",
        "content": "Peaceful vibes with Lord Shiva's divine aura 🌿🌌🕉️🙏🏼✨",
        "image": "images/social-6.png",
        "date": "2024-12-22",
        "link": "https://www.instagram.com/p/DD4Y_p8BhCS/",
    },
    {
        "id": 5,
        "platform": "LinkedIn",
        "content": "Mission accomplished: Final project submitted with the best dev squad @KIIT!\n\nProud to be part of the CodeComplete team, delivering a cutting-edge AI assistant that redefines user interaction.",
        "image": "images/social-5.png",
        "date": "2024-01-12",
        "link": "https://www.linkedin.com/posts/adyaprana21_codecomplete-teamkiit-include-activity-7316729214173335552-V1v6",
    },
    {
        "id": 4,
        "platform": "GitHub",
        "content": "A Mistral AI-powered chatbot built with Streamlit for real-time conversational experiences.\n\nCheck out the project on GitHub and contribute to the future of AI assistants! #AI #Streamlit #OpenSource",
        "image": "images/social-4.png",
        "date": "2025-01-15",
        "link": "https://github.com/Adyaprana/Nexora.ai",
    },
    {
        "id": 3,
        "platform": "Instagram",
        "content": (
            "Chilika Lake, where nature's beauty meets serene waters. Experience tranquility "
            "aboard a traditional boat. 🌊🛶"
        ),
        "image": "images/social-3.jpg",
        "date": "2024-06-28",
        "link": "https://www.instagram.com/p/C990z_lS_6Q/?img_index=1",
    },
    {
        "id": 2,
        "platform": "Twitter",
        "content": "🙏 Happy Teacher's Day 🙏\n\nThank you for teaching me how to read and write, for guiding me to distinguish between what is wrong and what is right. For allowing me to dream and soar as a kite, thank you for being my friend, mentor and light.",
        "image": "images/social-2.png",
        "date": "2024-01-18",
        "link": "https://x.com/Adyaprana21/status/1566700907924197376",
    },
    {
        "id": 1,
        "platform": "LinkedIn",
        "content": "🍽️ Introducing Rasaalaya – The Ultimate Restaurant Listing & Ordering Platform!\n\nI'm thrilled to present Rasaalaya, a fully responsive web application built with Flask. This platform offers a seamless dining experience.",
        "image": "images/social-1.png",
        "date": "2025-05-04",
        "link": "https://www.linkedin.com/feed/update/urn:li:activity:7327239063055273984/",
    },
]


# ================================================================
# EDUCATION
# ================================================================

education_data = [
    {
        "institution": "Kristu Jayanti University, Bangalore",
        "degree": "Master of Computer Applications",
        "period": "2025 - 2027",
        "description": "Specialized in AI/ML and DevOps",
        "logo": "static/images/KJU_Logo.png",
    },
    {
        "institution": "KIIT Deemed to be University",
        "degree": "Bachelor of Computer Applications",
        "period": "2022 - 2025",
        "description": "Specialized in AI/ML and Full-Stack Development",
        "logo": "static/images/kiit-logo.png",
    },
    {
        "institution": "NIST Higher Secondary School",
        "degree": "Higher Secondary Education",
        "period": "2020 - 2022",
        "description": "Science Stream with Computer Science",
        "logo": "static/images/nist-logo.png",
    },
]


# ================================================================
# FUTURE PROJECTS
# ================================================================

future_projects_data = [
    {
        "title": "THE-SAMACHAR-POST",
        "status": "In Progress",
        "description": (
            "A multilingual digital news platform supporting Odia and English, with category-based "
            "filtering and geographical news coverage. Designed to deliver accessible and reliable "
            "information across Odisha and beyond."
        ),
    },
    {
        "title": "MedAI Navigator",
        "status": "Planned",
        "description": (
            "An AI-assisted, multilingual health platform designed for personal health monitoring, "
            "wellness insights and accessible healthcare information."
        ),
    },
    {
        "title": "AI Hedge Fund",
        "status": "Prototype",
        "description": (
            "An experimental multi-agent financial research system for Indian equity markets, "
            "exploring AI-powered analysis, financial data integration and risk assessment."
        ),
    },
]


# =================================================================
# SHARED HELPERS
# =================================================================


def descending_id(record):
    """Sort content by its stable integer ID, newest additions first."""
    return record["id"]


# Sort once at startup so new entries can be added anywhere in the lists.
projects_data.sort(key=descending_id, reverse=True)
blog_posts.sort(key=descending_id, reverse=True)
social_posts.sort(key=descending_id, reverse=True)


def find_record(records, record_id):
    return next((item for item in records if item["id"] == record_id), None)


def related_records(records, record_id, limit):
    return [item for item in records if item["id"] != record_id][:limit]


@app.context_processor
def inject_site_context():
    return {
        "site_origin": SITE_ORIGIN,
        "current_year": date.today().year,
    }


@app.after_request
def set_response_headers(response):
    """Low-risk security defaults compatible with the existing templates."""
    response.headers.setdefault("X-Content-Type-Options", "nosniff")
    response.headers.setdefault("Referrer-Policy", "strict-origin-when-cross-origin")
    if response.status_code >= 400:
        response.headers.setdefault("X-Robots-Tag", "noindex")
    return response


# =================================================================
# PUBLIC PAGES
# =================================================================


@app.route("/")
def index():
    return render_template(
        "index.html",
        projects=projects_data,
        education=education_data,
        future_projects=future_projects_data,
    )


@app.route("/projects")
def projects():
    return redirect(url_for("index", _anchor="projects"), code=301)


@app.route("/project/<int:project_id>")
def project_detail(project_id):
    project = find_record(projects_data, project_id)
    is_ajax = request.headers.get("X-Requested-With") == "XMLHttpRequest"

    if project is None:
        if is_ajax:
            return jsonify({"error": "Project not found"}), 404
        abort(404)

    if is_ajax:
        response = jsonify(project)
    else:
        response = app.make_response(render_template(
            "project_detail.html",
            project=project,
            related_projects=related_records(projects_data, project_id, 2),
        ))

    # HTML and JSON share a URL, so caches must distinguish their requests.
    response.vary.add("X-Requested-With")
    return response


@app.route("/social")
def social():
    return render_template(
        "social.html",
        posts=social_posts,
        blog_posts=blog_posts,
    )


@app.route("/blog")
def blog():
    return redirect(url_for("social", view="blog"), code=301)


@app.route("/blog/<int:post_id>")
def blog_post(post_id):
    post = find_record(blog_posts, post_id)
    if post is None:
        abort(404)
    return render_template(
        "blog_post.html",
        post=post,
        related_posts=related_records(blog_posts, post_id, 3),
    )


@app.route("/certificates")
def certificates():
    return render_template("certificates.html")


# =================================================================
# SEARCH ENGINE DISCOVERY
# =================================================================


@app.route("/robots.txt")
def robots():
    return Response(
        "User-agent: *\n"
        "Allow: /\n"
        f"Sitemap: {SITE_ORIGIN}/sitemap.xml\n",
        mimetype="text/plain",
    )


@app.route("/sitemap.xml")
def sitemap():
    """Generate public URLs from the same data used by the portfolio."""
    namespace = "http://www.sitemaps.org/schemas/sitemap/0.9"
    root = ET.Element("urlset", xmlns=namespace)

    paths = [
        url_for("index"),
        url_for("social"),
        url_for("social", view="blog"),
        url_for("certificates"),
    ]
    paths.extend(url_for("project_detail", project_id=p["id"]) for p in projects_data)
    paths.extend(url_for("blog_post", post_id=p["id"]) for p in blog_posts)

    for path in paths:
        entry = ET.SubElement(root, "url")
        ET.SubElement(entry, "loc").text = SITE_ORIGIN + path

    return Response(
        ET.tostring(root, encoding="utf-8", xml_declaration=True),
        mimetype="application/xml",
    )


@app.route("/health")
def health():
    """Lightweight process health endpoint for deployment checks."""
    response = jsonify({"status": "ok"})
    response.headers["X-Robots-Tag"] = "noindex"
    response.headers["Cache-Control"] = "no-store"
    return response


# =================================================================
# RETIRED CONTACT FORM
# =================================================================


@app.route("/contact", methods=["POST"])
def contact():
    # The public site uses a direct email link. Do not accept or log messages
    # here, or claim delivery without a configured email service.
    return jsonify({
        "status": "error",
        "message": "The contact form has been retired. Please use the email link on the homepage.",
    }), 410


# =================================================================
# ERROR HANDLERS
# =================================================================


@app.errorhandler(404)
def not_found_error(error):
    return render_template("404.html"), 404


@app.errorhandler(500)
def internal_error(error):
    return render_template("500.html"), 500


# =================================================================
# LOCAL DEVELOPMENT ONLY
# =================================================================


if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=os.getenv("FLASK_DEBUG") == "1",
    )

