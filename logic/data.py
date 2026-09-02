
# logic/data.py

# -----------------------------------------------------------------------------
# CAREER DATABASE (EXPANDED & ENRICHED)
# -----------------------------------------------------------------------------
# Schema Definition:
# "Career Name": {
#     "skills": {
#         "Skill Name": { "required_level": int(1-10), "importance": float(0-1), "category": str }
#     },
#     "base_salary": int,
#     "salary_range": (min, max),
#     "stress_level": int(1-10),
#     "job_probability": float(0-1), # Market demand
#     "automation_risk": float(0-1), # Likelihood of AI displacement
#     "learning_curve": "Easy|Moderate|Hard|Extreme",
#     "years_to_entry": int, # Realistic time including prereqs
#     "market_trend": "Declining|Stable|Growing|Exploding",
#     "remote_friendliness": float(0-1),
#     "category": "Domain Category",
#     "description": "Short description."
# }

CAREER_DATABASE = {
    # --- ARTIFICIAL INTELLIGENCE & DATA ---
    "AI Research Scientist": {
        "skills": {
            "Python": {"required_level": 9, "importance": 1.0, "category": "Technical"},
            "PyTorch/TensorFlow": {"required_level": 9, "importance": 1.0, "category": "Technical"},
            "Linear Algebra": {"required_level": 9, "importance": 0.9, "category": "Analytical"},
            "Calculus": {"required_level": 8, "importance": 0.8, "category": "Analytical"},
            "Probability & Stats": {"required_level": 9, "importance": 0.9, "category": "Analytical"},
            "Research Methodology": {"required_level": 8, "importance": 0.8, "category": "Domain"},
            "NLP": {"required_level": 7, "importance": 0.7, "category": "Technical"},
            "Computer Vision": {"required_level": 7, "importance": 0.7, "category": "Technical"},
            "Paper Writing": {"required_level": 8, "importance": 0.6, "category": "Soft"},
            "C++": {"required_level": 6, "importance": 0.5, "category": "Technical"}
        },
        "base_salary": 160000,
        "salary_range": (130000, 250000),
        "stress_level": 7,
        "job_probability": 0.85,
        "automation_risk": 0.1,
        "learning_curve": "Extreme",
        "years_to_entry": 4,
        "market_trend": "Exploding",
        "remote_friendliness": 0.6,
        "category": "AI & Data",
        "description": "Push the boundaries of AI through novel research and algorithm development."
    },
    "Machine Learning Engineer": {
        "skills": {
            "Python": {"required_level": 9, "importance": 1.0, "category": "Technical"},
            "SQL": {"required_level": 7, "importance": 0.8, "category": "Technical"},
            "Docker": {"required_level": 7, "importance": 0.7, "category": "Tool"},
            "Linear Algebra": {"required_level": 7, "importance": 0.6, "category": "Analytical"},
            "Scikit-Learn": {"required_level": 9, "importance": 0.9, "category": "Technical"},
            "Deep Learning": {"required_level": 8, "importance": 0.9, "category": "Technical"},
            "Cloud Platforms (AWS/GCP)": {"required_level": 7, "importance": 0.8, "category": "Technical"},
            "MLOps": {"required_level": 6, "importance": 0.7, "category": "Domain"},
            "Data Pipelines": {"required_level": 7, "importance": 0.7, "category": "Technical"},
            "Git": {"required_level": 8, "importance": 0.6, "category": "Tool"}
        },
        "base_salary": 145000,
        "salary_range": (110000, 210000),
        "stress_level": 8,
        "job_probability": 0.94,
        "automation_risk": 0.2,
        "learning_curve": "Hard",
        "years_to_entry": 2,
        "market_trend": "Growing",
        "remote_friendliness": 0.8,
        "category": "AI & Data",
        "description": "Design, build, and deploy ML models into production environments."
    },
    "Data Scientist": {
        "skills": {
            "Python": {"required_level": 9, "importance": 1.0, "category": "Technical"},
            "R": {"required_level": 6, "importance": 0.5, "category": "Technical"},
            "Statistics": {"required_level": 9, "importance": 1.0, "category": "Analytical"},
            "SQL": {"required_level": 8, "importance": 0.9, "category": "Technical"},
            "Data Visualization": {"required_level": 8, "importance": 0.8, "category": "Domain"},
            "Machine Learning": {"required_level": 7, "importance": 0.7, "category": "Technical"},
            "Communication": {"required_level": 9, "importance": 0.9, "category": "Soft"},
            "Experiment Design": {"required_level": 7, "importance": 0.7, "category": "Analytical"}
        },
        "base_salary": 125000,
        "salary_range": (100000, 180000),
        "stress_level": 7,
        "job_probability": 0.90,
        "automation_risk": 0.3, # Code gen helps, but interpretation is key
        "learning_curve": "Hard",
        "years_to_entry": 2,
        "market_trend": "Stable",
        "remote_friendliness": 0.9,
        "category": "AI & Data",
        "description": "Extract insights from complex data to inform business strategy."
    },
    "Data Engineer": {
        "skills": {
            "Python": {"required_level": 8, "importance": 1.0, "category": "Technical"},
            "SQL": {"required_level": 10, "importance": 1.0, "category": "Technical"},
            "Spark/Hadoop": {"required_level": 8, "importance": 0.9, "category": "Technical"},
            "Data Warehousing": {"required_level": 8, "importance": 0.9, "category": "Domain"},
            "ETL Pipelines": {"required_level": 9, "importance": 1.0, "category": "Technical"},
            "Cloud Platforms (AWS/GCP)": {"required_level": 8, "importance": 0.8, "category": "Technical"},
            "Scala/Java": {"required_level": 6, "importance": 0.6, "category": "Technical"}
        },
        "base_salary": 135000,
        "salary_range": (110000, 190000),
        "stress_level": 6,
        "job_probability": 0.95,
        "automation_risk": 0.3,
        "learning_curve": "Moderate",
        "years_to_entry": 2,
        "market_trend": "Growing",
        "remote_friendliness": 0.8,
        "category": "AI & Data",
        "description": "Build the infrastructure and pipelines that store and process massive data."
    },
    "AI Product Manager": {
        "skills": {
            "Product Strategy": {"required_level": 9, "importance": 1.0, "category": "Domain"},
            "AI Fundamentals": {"required_level": 7, "importance": 0.9, "category": "Technical"},
            "Data Analysis": {"required_level": 7, "importance": 0.8, "category": "Analytical"},
            "Stakeholder Mgmt": {"required_level": 9, "importance": 0.9, "category": "Soft"},
            "Agile": {"required_level": 8, "importance": 0.7, "category": "Process"},
            "UX Basics": {"required_level": 6, "importance": 0.6, "category": "Domain"}
        },
        "base_salary": 140000,
        "salary_range": (110000, 220000),
        "stress_level": 8,
        "job_probability": 0.88,
        "automation_risk": 0.1,
        "learning_curve": "Moderate",
        "years_to_entry": 3,
        "market_trend": "Exploding",
        "remote_friendliness": 0.7,
        "category": "AI & Data",
        "description": "Bridge the gap between AI technical capabilities and business needs."
    },
     "Prompt Engineer": {
        "skills": {
            "LLM Architecture": {"required_level": 6, "importance": 0.9, "category": "Technical"},
            "Python": {"required_level": 6, "importance": 0.8, "category": "Technical"},
            "Creative Writing": {"required_level": 9, "importance": 0.9, "category": "Soft"},
            "Logic & Reasoning": {"required_level": 9, "importance": 0.9, "category": "Analytical"},
            "API Integration": {"required_level": 5, "importance": 0.6, "category": "Technical"}
        },
        "base_salary": 110000,
        "salary_range": (80000, 180000),
        "stress_level": 5,
        "job_probability": 0.80, # Volatile but currently high
        "automation_risk": 0.6, # Ideally AI prompts itself eventually
        "learning_curve": "Easy",
        "years_to_entry": 1,
        "market_trend": "Exploding",
        "remote_friendliness": 1.0,
        "category": "AI & Data",
        "description": " optimize AI model outputs through crafted inputs and system instructions."
    },

    # --- SOFTWARE ENGINEERING ---
    "Backend Developer": {
        "skills": {
            "Python": {"required_level": 8, "importance": 0.9, "category": "Technical"},
            "Java/Go": {"required_level": 7, "importance": 0.7, "category": "Technical"},
            "SQL": {"required_level": 8, "importance": 0.9, "category": "Technical"},
            "REST APIs": {"required_level": 9, "importance": 1.0, "category": "Technical"},
            "System Design": {"required_level": 7, "importance": 0.8, "category": "Domain"},
            "Docker": {"required_level": 6, "importance": 0.6, "category": "Tool"},
            "Testing": {"required_level": 7, "importance": 0.7, "category": "Technical"}
        },
        "base_salary": 120000,
        "salary_range": (90000, 180000),
        "stress_level": 6,
        "job_probability": 0.93,
        "automation_risk": 0.4,
        "learning_curve": "Moderate",
        "years_to_entry": 2,
        "market_trend": "Stable",
        "remote_friendliness": 0.9,
        "category": "Software Eng",
        "description": "Build the server-side logic and database interactions of applications."
    },
    "Frontend Developer": {
        "skills": {
            "JavaScript": {"required_level": 9, "importance": 1.0, "category": "Technical"},
            "React/Vue": {"required_level": 9, "importance": 1.0, "category": "Technical"},
            "HTML/CSS": {"required_level": 9, "importance": 0.8, "category": "Technical"},
            "TypeScript": {"required_level": 8, "importance": 0.9, "category": "Technical"},
            "UX/UI Principles": {"required_level": 6, "importance": 0.6, "category": "Domain"},
            "Responsiveness": {"required_level": 8, "importance": 0.8, "category": "Technical"},
            "Web Performance": {"required_level": 7, "importance": 0.6, "category": "Technical"}
        },
        "base_salary": 110000,
        "salary_range": (80000, 160000),
        "stress_level": 6,
        "job_probability": 0.92,
        "automation_risk": 0.5, # UI generation is getting good
        "learning_curve": "Moderate",
        "years_to_entry": 1,
        "market_trend": "Stable",
        "remote_friendliness": 1.0,
        "category": "Software Eng",
        "description": "Create the visual and interactive parts of web applications."
    },
    "Full Stack Developer": {
        "skills": {
            "JavaScript": {"required_level": 9, "importance": 1.0, "category": "Technical"},
            "React/Vue": {"required_level": 8, "importance": 0.9, "category": "Technical"},
            "Node.js/Python": {"required_level": 8, "importance": 0.9, "category": "Technical"},
            "SQL": {"required_level": 7, "importance": 0.8, "category": "Technical"},
            "REST APIs": {"required_level": 8, "importance": 0.9, "category": "Technical"},
            "DevOps Basics": {"required_level": 6, "importance": 0.6, "category": "Domain"},
            "Git": {"required_level": 8, "importance": 0.7, "category": "Tool"}
        },
        "base_salary": 125000,
        "salary_range": (95000, 190000),
        "stress_level": 7,
        "job_probability": 0.96,
        "automation_risk": 0.4,
        "learning_curve": "Hard",
        "years_to_entry": 2,
        "market_trend": "Growing",
        "remote_friendliness": 0.9,
        "category": "Software Eng",
        "description": "Handle both client-side and server-side development."
    },
    "iOS Developer": {
        "skills": {
            "Swift": {"required_level": 9, "importance": 1.0, "category": "Technical"},
            "SwiftUI/UIKit": {"required_level": 9, "importance": 1.0, "category": "Technical"},
            "Xcode": {"required_level": 8, "importance": 0.9, "category": "Tool"},
            "Core Data": {"required_level": 7, "importance": 0.7, "category": "Technical"},
            "Human Interface Guidelines": {"required_level": 8, "importance": 0.8, "category": "Domain"},
            "Git": {"required_level": 7, "importance": 0.6, "category": "Tool"}
        },
        "base_salary": 125000,
        "salary_range": (100000, 180000),
        "stress_level": 6,
        "job_probability": 0.89,
        "automation_risk": 0.3,
        "learning_curve": "Moderate",
        "years_to_entry": 2,
        "market_trend": "Stable",
        "remote_friendliness": 0.9,
        "category": "Software Eng",
        "description": "Build native applications for the Apple ecosystem."
    },

    # --- INFRASTRUCTURE & CYBERSECURITY ---
    "DevOps Engineer": {
        "skills": {
            "Linux": {"required_level": 9, "importance": 1.0, "category": "Technical"},
            "Cloud Platforms (AWS/GCP)": {"required_level": 9, "importance": 1.0, "category": "Technical"},
            "Docker": {"required_level": 9, "importance": 0.9, "category": "Tool"},
            "Kubernetes": {"required_level": 8, "importance": 0.9, "category": "Domain"},
            "CI/CD": {"required_level": 9, "importance": 0.9, "category": "Process"},
            "Terraform": {"required_level": 8, "importance": 0.8, "category": "Tool"},
            "Python/Go": {"required_level": 7, "importance": 0.7, "category": "Technical"}
        },
        "base_salary": 130000,
        "salary_range": (100000, 190000),
        "stress_level": 9,
        "job_probability": 0.95,
        "automation_risk": 0.2,
        "learning_curve": "Hard",
        "years_to_entry": 3,
        "market_trend": "Growing",
        "remote_friendliness": 0.8,
        "category": "Infra & Security",
        "description": "Bridge development and operations to ensure smooth deployment and uptime."
    },
    "Cybersecurity Analyst": {
        "skills": {
            "Networking": {"required_level": 9, "importance": 1.0, "category": "Technical"},
            "Linux": {"required_level": 8, "importance": 0.9, "category": "Technical"},
            "Risk Analysis": {"required_level": 8, "importance": 0.9, "category": "Analytical"},
            "SIEM Tools": {"required_level": 7, "importance": 0.8, "category": "Tool"},
            "Incident Response": {"required_level": 8, "importance": 1.0, "category": "Domain"},
            "Python": {"required_level": 6, "importance": 0.6, "category": "Technical"}
        },
        "base_salary": 105000,
        "salary_range": (80000, 150000),
        "stress_level": 8,
        "job_probability": 0.97,
        "automation_risk": 0.1,
        "learning_curve": "Moderate",
        "years_to_entry": 2,
        "market_trend": "Growing",
        "remote_friendliness": 0.7,
        "category": "Infra & Security",
        "description": "Protect an organization's systems and networks from cyber threats."
    },
    "Penetration Tester": {
        "skills": {
            "Networking": {"required_level": 9, "importance": 0.9, "category": "Technical"},
            "Linux": {"required_level": 9, "importance": 0.9, "category": "Technical"},
            "Python/Scripting": {"required_level": 8, "importance": 0.8, "category": "Technical"},
            "Ethical Hacking": {"required_level": 9, "importance": 1.0, "category": "Domain"},
            "Web Security": {"required_level": 8, "importance": 0.8, "category": "Technical"},
            "Report Writing": {"required_level": 7, "importance": 0.7, "category": "Soft"}
        },
        "base_salary": 120000,
        "salary_range": (90000, 180000),
        "stress_level": 7,
        "job_probability": 0.92,
        "automation_risk": 0.1,
        "learning_curve": "Hard",
        "years_to_entry": 3,
        "market_trend": "Growing",
        "remote_friendliness": 0.9,
        "category": "Infra & Security",
        "description": "Simulate cyberattacks to identify vulnerabilities before malicious hackers do."
    },
    "Cloud Architect": {
        "skills": {
            "Cloud Platforms (AWS/GCP)": {"required_level": 10, "importance": 1.0, "category": "Technical"},
            "System Design": {"required_level": 9, "importance": 1.0, "category": "Domain"},
            "Networking": {"required_level": 8, "importance": 0.8, "category": "Technical"},
            "Security Best Practices": {"required_level": 8, "importance": 0.8, "category": "Domain"},
            "Communication": {"required_level": 9, "importance": 0.9, "category": "Soft"},
            "Cost Management": {"required_level": 8, "importance": 0.7, "category": "Analytical"}
        },
        "base_salary": 160000,
        "salary_range": (130000, 250000),
        "stress_level": 8,
        "job_probability": 0.93,
        "automation_risk": 0.1,
        "learning_curve": "Extreme",
        "years_to_entry": 5,
        "market_trend": "Growing",
        "remote_friendliness": 0.8,
        "category": "Infra & Security",
        "description": "Design complete cloud environments and strategies for organizations."
    },

    # --- BUSINESS & PRODUCT ---
    "Product Manager": {
        "skills": {
            "Product Strategy": {"required_level": 9, "importance": 1.0, "category": "Domain"},
            "User Research": {"required_level": 8, "importance": 0.9, "category": "Analytical"},
            "Data Analysis": {"required_level": 7, "importance": 0.7, "category": "Analytical"},
            "Prioritization": {"required_level": 9, "importance": 1.0, "category": "Soft"},
            "Communication": {"required_level": 10, "importance": 1.0, "category": "Soft"},
            "Agile": {"required_level": 8, "importance": 0.6, "category": "Process"}
        },
        "base_salary": 130000,
        "salary_range": (100000, 200000),
        "stress_level": 8,
        "job_probability": 0.89,
        "automation_risk": 0.2,
        "learning_curve": "Moderate",
        "years_to_entry": 3,
        "market_trend": "Stable",
        "remote_friendliness": 0.7,
        "category": "Business & Product",
        "description": "Set the vision and roadmap for products to deliver customer value."
    },
    "Technical Program Manager": {
        "skills": {
            "Project Management": {"required_level": 9, "importance": 1.0, "category": "Process"},
            "Communication": {"required_level": 9, "importance": 1.0, "category": "Soft"},
            "Risk Management": {"required_level": 8, "importance": 0.8, "category": "Analytical"},
            "Software Architecture Basics": {"required_level": 6, "importance": 0.7, "category": "Technical"},
            "Agile": {"required_level": 9, "importance": 0.9, "category": "Process"}
        },
        "base_salary": 145000,
        "salary_range": (115000, 210000),
        "stress_level": 8,
        "job_probability": 0.87,
        "automation_risk": 0.2,
        "learning_curve": "Moderate",
        "years_to_entry": 4,
        "market_trend": "Stable",
        "remote_friendliness": 0.7,
        "category": "Business & Product",
        "description": "Lead complex technical projects involving multiple engineering teams."
    },
    "Business Analyst": {
        "skills": {
            "SQL": {"required_level": 7, "importance": 0.9, "category": "Technical"},
            "Excel/Sheets": {"required_level": 9, "importance": 1.0, "category": "Tool"},
            "Data Visualization": {"required_level": 7, "importance": 0.8, "category": "Domain"},
            "Requirements Gathering": {"required_level": 8, "importance": 0.9, "category": "Soft"},
            "Communication": {"required_level": 8, "importance": 0.8, "category": "Soft"},
            "Process Modelling": {"required_level": 6, "importance": 0.6, "category": "Analytical"}
        },
        "base_salary": 90000,
        "salary_range": (65000, 130000),
        "stress_level": 5,
        "job_probability": 0.85,
        "automation_risk": 0.5,
        "learning_curve": "Easy",
        "years_to_entry": 1,
        "market_trend": "Declining", # Shifting to Data Analyst
        "remote_friendliness": 0.6,
        "category": "Business & Product",
        "description": "Analyze business processes and data to identify improvements."
    },

    # --- DESIGN & CREATIVE ---
    "Product Designer (UI/UX)": {
        "skills": {
            "Figma/Sketch": {"required_level": 9, "importance": 1.0, "category": "Tool"},
            "User Research": {"required_level": 8, "importance": 0.9, "category": "Analytical"},
            "Prototyping": {"required_level": 8, "importance": 0.8, "category": "Technical"},
            "Interaction Design": {"required_level": 8, "importance": 0.8, "category": "Domain"},
            "Visual Design": {"required_level": 9, "importance": 0.9, "category": "Domain"},
            "HTML/CSS Basics": {"required_level": 5, "importance": 0.5, "category": "Technical"}
        },
        "base_salary": 110000,
        "salary_range": (80000, 170000),
        "stress_level": 6,
        "job_probability": 0.88,
        "automation_risk": 0.3,
        "learning_curve": "Moderate",
        "years_to_entry": 2,
        "market_trend": "Stable",
        "remote_friendliness": 0.9,
        "category": "Design & Creative",
        "description": "Design intuitive and beautiful user interfaces and experiences."
    },

    # --- EMERGING & SPECIALIZED ---
    "Blockchain Developer": {
        "skills": {
            "Solidity/Rust": {"required_level": 8, "importance": 1.0, "category": "Technical"},
            "Cryptography Basics": {"required_level": 7, "importance": 0.8, "category": "Analytical"},
            "Smart Contracts": {"required_level": 9, "importance": 1.0, "category": "Domain"},
            "Web3.js": {"required_level": 7, "importance": 0.8, "category": "Technical"},
            "Distributed Systems": {"required_level": 7, "importance": 0.7, "category": "Technical"}
        },
        "base_salary": 140000,
        "salary_range": (100000, 220000),
        "stress_level": 7,
        "job_probability": 0.75, # Niche
        "automation_risk": 0.2,
        "learning_curve": "Hard",
        "years_to_entry": 2,
        "market_trend": "Volatile",
        "remote_friendliness": 1.0,
        "category": "Specialized",
        "description": "Build decentralized applications and smart contracts."
    },
    "Robotics Software Engineer": {
        "skills": {
            "C++": {"required_level": 9, "importance": 1.0, "category": "Technical"},
            "Python": {"required_level": 8, "importance": 0.9, "category": "Technical"},
            "ROS (Robot Operating System)": {"required_level": 9, "importance": 1.0, "category": "Domain"},
            "Linear Algebra": {"required_level": 8, "importance": 0.8, "category": "Analytical"},
            "Control Theory": {"required_level": 7, "importance": 0.8, "category": "Domain"},
            "Computer Vision": {"required_level": 6, "importance": 0.6, "category": "Technical"}
        },
        "base_salary": 135000,
        "salary_range": (100000, 190000),
        "stress_level": 7,
        "job_probability": 0.82,
        "automation_risk": 0.1,
        "learning_curve": "Extreme",
        "years_to_entry": 3,
        "market_trend": "Growing",
        "remote_friendliness": 0.2, # Hardware usually needs on-site
        "category": "Specialized",
        "description": "Develop the brain and navigation systems for robots and autonomous machines."
    },

    # --- MARKETING & SALES ---
    "Digital Marketer": {
        "skills": {
            "SEO/SEM": {"required_level": 8, "importance": 1.0, "category": "Domain"},
            "Content Strategy": {"required_level": 7, "importance": 0.9, "category": "Creative"},
            "Data Analytics": {"required_level": 6, "importance": 0.8, "category": "Analytical"},
            "Social Media Algorithms": {"required_level": 8, "importance": 0.9, "category": "Domain"},
            "Copywriting": {"required_level": 7, "importance": 0.8, "category": "Creative"},
            "CRM Tools": {"required_level": 6, "importance": 0.6, "category": "Tool"}
        },
        "base_salary": 75000,
        "salary_range": (50000, 120000),
        "stress_level": 6,
        "job_probability": 0.85,
        "automation_risk": 0.6, # AI generates content/ads
        "learning_curve": "Easy",
        "years_to_entry": 1,
        "market_trend": "Growing",
        "remote_friendliness": 0.9,
        "category": "Business & Product",
        "description": "Drive brand growth through online channels and data-driven campaigns."
    },
    "Sales Representative": {
        "skills": {
            "Negotiation": {"required_level": 9, "importance": 1.0, "category": "Soft"},
            "Communication": {"required_level": 9, "importance": 1.0, "category": "Soft"},
            "CRM Tools": {"required_level": 7, "importance": 0.8, "category": "Tool"},
            "Lead Generation": {"required_level": 8, "importance": 0.9, "category": "Domain"},
            "Product Knowledge": {"required_level": 7, "importance": 0.7, "category": "Domain"}
        },
        "base_salary": 60000, # High commission variance
        "salary_range": (40000, 150000),
        "stress_level": 8,
        "job_probability": 0.90,
        "automation_risk": 0.4,
        "learning_curve": "Easy",
        "years_to_entry": 0, # Entry level often available
        "market_trend": "Stable",
        "remote_friendliness": 0.5,
        "category": "Business & Product",
        "description": "Sell products or services to customers, relying on persuasion and relationships."
    },

    # --- FINANCE & LEGAL ---
    "Investment Banker": {
        "skills": {
            "Financial Modeling": {"required_level": 9, "importance": 1.0, "category": "Analytical"},
            "Excel/Sheets": {"required_level": 10, "importance": 1.0, "category": "Tool"},
            "Accounting": {"required_level": 9, "importance": 0.9, "category": "Domain"},
            "Valuation": {"required_level": 9, "importance": 0.9, "category": "Analytical"},
            "Presentation": {"required_level": 8, "importance": 0.8, "category": "Soft"},
            "Corporate Law Basics": {"required_level": 6, "importance": 0.6, "category": "Domain"}
        },
        "base_salary": 110000, # High bonus
        "salary_range": (100000, 300000),
        "stress_level": 10,
        "job_probability": 0.70, # Competitive
        "automation_risk": 0.4,
        "learning_curve": "Hard",
        "years_to_entry": 2,
        "market_trend": "Stable",
        "remote_friendliness": 0.3,
        "category": "Finance & Legal",
        "description": "Advise companies on mergers, acquisitions, and capital raising."
    },

    # --- ENGINEERING (NON-SW) ---
    "Mechanical Engineer": {
        "skills": {
            "CAD Design": {"required_level": 9, "importance": 1.0, "category": "Tool"},
            "Thermodynamics": {"required_level": 8, "importance": 0.9, "category": "Domain"},
            "Materials Science": {"required_level": 7, "importance": 0.8, "category": "Domain"},
            "Physics": {"required_level": 8, "importance": 0.8, "category": "Analytical"},
            "Manufacturing Processes": {"required_level": 7, "importance": 0.8, "category": "Domain"},
            "MATLAB": {"required_level": 6, "importance": 0.6, "category": "Technical"}
        },
        "base_salary": 85000,
        "salary_range": (70000, 130000),
        "stress_level": 6,
        "job_probability": 0.85,
        "automation_risk": 0.1,
        "learning_curve": "Hard",
        "years_to_entry": 4, # Degree usually req
        "market_trend": "Stable",
        "remote_friendliness": 0.1,
        "category": "Engineering",
        "description": "Design and manufacture mechanical systems and devices."
    },
    
    # --- CREATIVE ---
    "Graphic Designer": {
        "skills": {
            "Adobe Creative Suite": {"required_level": 9, "importance": 1.0, "category": "Tool"},
            "Visual Design": {"required_level": 9, "importance": 1.0, "category": "Creative"},
            "Typography": {"required_level": 8, "importance": 0.8, "category": "Creative"},
            "Branding": {"required_level": 8, "importance": 0.9, "category": "Domain"},
            "Layout Design": {"required_level": 8, "importance": 0.8, "category": "Creative"}
        },
        "base_salary": 60000,
        "salary_range": (40000, 90000),
        "stress_level": 5,
        "job_probability": 0.80, # Saturation
        "automation_risk": 0.7, # GenAI high impact
        "learning_curve": "Moderate",
        "years_to_entry": 1,
        "market_trend": "Declining",
        "remote_friendliness": 0.9,
        "category": "Design & Creative",
        "description": "Create visual concepts to communicate ideas that inspire and inform."
    }
}

# -----------------------------------------------------------------------------
# SKILL PREREQUISITES (DAG)
# -----------------------------------------------------------------------------
# DAG Logic: Child requires Parent.
# "Child Skill": ["Parent Skill 1", "Parent Skill 2"]

SKILL_PREREQUISITES = {
    # -- Math & Foundation --
    "Statistics": ["Probability & Stats"],
    "Probability & Stats": ["Math Basics"],
    "Calculus": ["Math Basics"],
    "Linear Algebra": ["Math Basics"],
    
    # -- Programming --
    "Python": ["Programming Basics"],
    "JavaScript": ["Programming Basics"],
    "Java/Go": ["Programming Basics"],
    "C++": ["Programming Basics"],
    "Solidity/Rust": ["Programming Basics"],
    "Swift": ["Programming Basics"],
    
    # -- Data & AI --
    "Data Analysis": ["Python", "Statistics"],
    "Data Visualization": ["Data Analysis"],
    "Scikit-Learn": ["Python", "Statistics"],
    "Machine Learning": ["Python", "Linear Algebra", "Probability & Stats"],
    "Deep Learning": ["Machine Learning", "Calculus"],
    "PyTorch/TensorFlow": ["Deep Learning"],
    "NLP": ["Deep Learning"],
    "Computer Vision": ["Deep Learning"],
    "LLM Architecture": ["NLP", "Deep Learning"],
    "Prompt Engineering": ["Generative AI Basics"],
    
    # -- Web & Backend --
    "HTML/CSS": ["Web Basics"],
    "React/Vue": ["JavaScript", "HTML/CSS"],
    "TypeScript": ["JavaScript"],
    "Node.js/Python": ["Programming Basics"],
    "REST APIs": ["Web Basics"],
    "Web3.js": ["JavaScript", "Blockchain Basics"],
    
    # -- Infrastructure --
    "Linux": ["Computer Science Basics"],
    "Docker": ["Linux"],
    "Kubernetes": ["Docker", "Networking"],
    "Cloud Platforms (AWS/GCP)": ["Linux", "Networking"],
    "Terraform": ["Cloud Platforms (AWS/GCP)"],
    "CI/CD": ["Git"],
    
    # -- Security --
    "Networking": ["Computer Science Basics"],
    "Web Security": ["Web Basics", "Networking"],
    "Ethical Hacking": ["Networking", "Linux", "Scripting"],
    "Cryptography Basics": ["Math Basics"],
    
    # -- Product & Design --
    "User Research": ["Design Basics"],
    "Interaction Design": ["Design Basics"],
    "Visual Design": ["Design Basics"],
    "Figma/Sketch": ["Design Basics"],
    "Product Strategy": ["Business Basics"],
    "Agile": ["Project Management Basics"]
}

# -----------------------------------------------------------------------------
# DETAILED SKILL RESOURCES
# -----------------------------------------------------------------------------
SKILL_DETAILS = {
    # --- MATH & ANALYTICAL ---
    "Math Basics": {
        "difficulty": 3, "avg_learning_months": 2, "decay_rate": "Low",
        "course": "Khan Academy Pre-calc", "project": "Solve logic puzzles"
    },
    "Linear Algebra": {
        "difficulty": 7, "avg_learning_months": 3, "decay_rate": "Low",
        "course": "MIT 18.06 or 3Blue1Brown", "project": "Build a mini graphics engine"
    },
    "Calculus": {
        "difficulty": 7, "avg_learning_months": 3, "decay_rate": "Low",
        "course": "Khan Academy Calculus 1 & 2", "project": "Optimize a cost function code"
    },
    "Probability & Stats": {
        "difficulty": 6, "avg_learning_months": 3, "decay_rate": "Low",
        "course": "Harvard Stat 110", "project": "Analyze a real-world dataset"
    },
    "Statistics": {
        "difficulty": 6, "avg_learning_months": 3, "decay_rate": "Low",
        "course": "Coursera Statistics with Python", "project": "A/B Testing Simulation"
    },
    "Physics": {
        "difficulty": 8, "avg_learning_months": 4, "decay_rate": "Low",
        "course": "Feynman Lectures", "project": "Physics Engine in Python"
    },
    "Logic & Reasoning": {
        "difficulty": 5, "avg_learning_months": 2, "decay_rate": "Low",
        "course": "Introduction to Logic (Stanford)", "project": "Write a Prolog solver"
    },
    
    # --- PROGRAMMING & DEV ---
    "Programming Basics": {
        "difficulty": 3, "avg_learning_months": 1, "decay_rate": "Low",
        "course": "CS50 or Codecademy", "project": "Text-based adventure game"
    },
    "Python": {
        "difficulty": 4, "avg_learning_months": 2, "decay_rate": "Medium",
        "course": "Python Crash Course", "project": "Web Scraper or Discord Bot"
    },
    "JavaScript": {
        "difficulty": 4, "avg_learning_months": 2, "decay_rate": "High",
        "course": "The Odin Project", "project": "Interactive To-Do List"
    },
    "TypeScript": {
        "difficulty": 5, "avg_learning_months": 1, "decay_rate": "Medium",
        "course": "TypeScript Handbook", "project": "Refactor JS app to TS"
    },
    "C++": {
        "difficulty": 8, "avg_learning_months": 4, "decay_rate": "Low",
        "course": "LearnCpp.com", "project": "Memory management simulator"
    },
    "Java/Go": {
        "difficulty": 6, "avg_learning_months": 3, "decay_rate": "Medium",
        "course": "Head First Java / Go by Example", "project": "Multi-threaded chat server"
    },
    "Scala/Java": {
        "difficulty": 7, "avg_learning_months": 3, "decay_rate": "Medium",
        "course": "Functional Programming in Scala", "project": "Distributed data processor"
    },
    "Python/Go": {
        "difficulty": 6, "avg_learning_months": 3, "decay_rate": "Medium",
        "course": "Go for Pythonistas", "project": "Microservice with gRPC"
    },
    "Python/Scripting": {
        "difficulty": 4, "avg_learning_months": 2, "decay_rate": "Medium",
        "course": "Automate the Boring Stuff", "project": "System cleanup scripts"
    },
    "Swift": {
        "difficulty": 5, "avg_learning_months": 3, "decay_rate": "High",
        "course": "Hacking with Swift", "project": "iOS Note-taking App"
    },
    "Solidity/Rust": {
        "difficulty": 8, "avg_learning_months": 4, "decay_rate": "High",
        "course": "CryptoZombies / Rust Book", "project": "Smart Contract Betting Game"
    },
    "MATLAB": {
        "difficulty": 5, "avg_learning_months": 2, "decay_rate": "Low",
        "course": "MATLAB Onramp", "project": "Signal Processing Script"
    },
    "R": {
        "difficulty": 5, "avg_learning_months": 2, "decay_rate": "Medium",
        "course": "R for Data Science", "project": "Statistical Analysis Report"
    },
    "SQL": {
        "difficulty": 4, "avg_learning_months": 1, "decay_rate": "Low",
        "course": "SQLZoo / Mode Analytics", "project": "Relational DB for a Store"
    },
    # --- WEB & FRAMEWORKS ---
    "HTML/CSS": {
        "difficulty": 3, "avg_learning_months": 1, "decay_rate": "High",
        "course": "MDN Web Docs", "project": "Personal Portfolio Site"
    },
    "HTML/CSS Basics": {
        "difficulty": 2, "avg_learning_months": 1, "decay_rate": "Medium",
        "course": "FreeCodeCamp", "project": "Simple Landing Page"
    },
    "React/Vue": {
        "difficulty": 6, "avg_learning_months": 2, "decay_rate": "High",
        "course": "Fullstack Open / VP Docs", "project": "Netflix Clone"
    },
    "Node.js/Python": {
        "difficulty": 5, "avg_learning_months": 2, "decay_rate": "Medium",
        "course": "The Node.js Handbook", "project": "REST API for Social App"
    },
    "SwiftUI/UIKit": {
        "difficulty": 6, "avg_learning_months": 3, "decay_rate": "High",
        "course": "100 Days of SwiftUI", "project": "Weather App IOS"
    },
    "Web3.js": {
        "difficulty": 6, "avg_learning_months": 2, "decay_rate": "High",
        "course": "Ethereum.org Docs", "project": "Connect Wallet Button"
    },
    "REST APIs": {
        "difficulty": 5, "avg_learning_months": 1, "decay_rate": "Low",
        "course": "RESTful Web Services", "project": "Wrap a Public API"
    },
    
    # --- AI & DATA ---
    "Machine Learning": {
        "difficulty": 8, "avg_learning_months": 4, "decay_rate": "High",
        "course": "Andrew Ng ML (Coursera)", "project": "Housing Price Predictor"
    },
    "Deep Learning": {
        "difficulty": 9, "avg_learning_months": 4, "decay_rate": "High",
        "course": "Fast.ai", "project": "Image Classifier (CNN)"
    },
    "PyTorch/TensorFlow": {
        "difficulty": 8, "avg_learning_months": 2, "decay_rate": "High",
        "course": "PyTorch Blitz", "project": "Transformer Model"
    },
    "NLP": {
        "difficulty": 8, "avg_learning_months": 3, "decay_rate": "Very High",
        "course": "Hugging Face Course", "project": "Twitter Sentiment Analysis"
    },
    "Computer Vision": {
        "difficulty": 8, "avg_learning_months": 3, "decay_rate": "High",
        "course": "OpenCV Tutorials", "project": "Face Detection System"
    },
    "Scikit-Learn": {
        "difficulty": 5, "avg_learning_months": 1, "decay_rate": "Medium",
        "course": "Scikit-Learn Docs", "project": "Iris Classification"
    },
    "Data Analysis": {
        "difficulty": 5, "avg_learning_months": 2, "decay_rate": "Medium",
        "course": "Google Data Analytics Cert", "project": "Sales Trend Report"
    },
    "Data Analytics": { # Duplicate mapping
        "difficulty": 5, "avg_learning_months": 2, "decay_rate": "Medium",
        "course": "DataCamp", "project": "Customer Churn Analysis"
    },
    "Data Visualization": {
        "difficulty": 4, "avg_learning_months": 1, "decay_rate": "Medium",
        "course": "Tableau/PowerBI Basics", "project": "Interactive Dashboard"
    },
    "Data Pipelines": {
        "difficulty": 7, "avg_learning_months": 3, "decay_rate": "Medium",
        "course": "Data Engineering Zoomcamp", "project": "Airflow ETL Job"
    },
    "ETL Pipelines": { # Similar to Data Pipelines
        "difficulty": 7, "avg_learning_months": 3, "decay_rate": "Medium",
        "course": "Udacity Data Eng", "project": "CSV to SQL Loader"
    },
    "Data Warehousing": {
        "difficulty": 6, "avg_learning_months": 2, "decay_rate": "Low",
        "course": "Kimball Method", "project": "Star Schema Design"
    },
    "Spark/Hadoop": {
        "difficulty": 8, "avg_learning_months": 3, "decay_rate": "Medium",
        "course": "Spark: The Definitive Guide", "project": "Big Data Word Count"
    },
    "MLOps": {
        "difficulty": 7, "avg_learning_months": 2, "decay_rate": "Very High",
        "course": "Full Stack Deep Learning", "project": "Model Deployment Pipeline"
    },
    "LLM Architecture": {
        "difficulty": 9, "avg_learning_months": 3, "decay_rate": "Extreme",
        "course": "Andrej Karpathy's Zero to Hero", "project": "Fine-tune a Llama model"
    },
    "AI Fundamentals": {
        "difficulty": 6, "avg_learning_months": 2, "decay_rate": "High",
        "course": "AI for Everyone", "project": "Identifying AI Use Cases"
    },
    "ROS (Robot Operating System)": {
        "difficulty": 8, "avg_learning_months": 4, "decay_rate": "High",
        "course": "ROS2 Documentation", "project": "Simulate a Moving Robot"
    },
    # --- INFRA & SECURITY ---
    "Linux": {
        "difficulty": 5, "avg_learning_months": 2, "decay_rate": "Low",
        "course": "Linux Journey", "project": "Setup Home Server"
    },
    "Docker": {
        "difficulty": 5, "avg_learning_months": 1, "decay_rate": "Medium",
        "course": "Docker Mastery", "project": "Containerize a Flask App"
    },
    "Kubernetes": {
        "difficulty": 9, "avg_learning_months": 3, "decay_rate": "Medium",
        "course": "K8s The Hard Way", "project": "Deploy Microservice Cluster"
    },
    "Cloud Platforms (AWS/GCP)": {
        "difficulty": 6, "avg_learning_months": 3, "decay_rate": "Medium",
        "course": "AWS Solutions Architect", "project": "Serverless API"
    },
    "Terraform": {
        "difficulty": 6, "avg_learning_months": 1, "decay_rate": "Medium",
        "course": "HashiCorp Learn", "project": "Infrastructure as Code AWS"
    },
    "CI/CD": {
        "difficulty": 6, "avg_learning_months": 1, "decay_rate": "Medium",
        "course": "GitLab CI Docs", "project": "Auto-test Pipeline"
    },
    "Networking": {
        "difficulty": 7, "avg_learning_months": 2, "decay_rate": "Low",
        "course": "CompTIA Network+", "project": "Packet Analysis with Wireshark"
    },
    "Web Security": {
        "difficulty": 7, "avg_learning_months": 2, "decay_rate": "High",
        "course": "OWASP Top 10", "project": "Pentest your own specific app"
    },
    "Ethical Hacking": {
        "difficulty": 8, "avg_learning_months": 4, "decay_rate": "High",
        "course": "TryHackMe / HackTheBox", "project": "CTF Challenges"
    },
    "Cryptography Basics": {
        "difficulty": 8, "avg_learning_months": 2, "decay_rate": "Low",
        "course": "Crypto Hack", "project": "Implement RSA / AES"
    },
    "SIEM Tools": {
        "difficulty": 6, "avg_learning_months": 2, "decay_rate": "Medium",
        "course": "Splunk Fundamentals", "project": "Set up Security Monitoring"
    },
    "Incident Response": {
        "difficulty": 7, "avg_learning_months": 2, "decay_rate": "Low",
        "course": "Blue Team Level 1", "project": "Mock Breach Simulation"
    },
    "Security Best Practices": {
        "difficulty": 5, "avg_learning_months": 1, "decay_rate": "Low",
        "course": "Google Cybersecurity Cert", "project": "Security Audit Checklist"
    },
    "Distributed Systems": {
        "difficulty": 9, "avg_learning_months": 4, "decay_rate": "Medium",
        "course": "MIT 6.824", "project": "Build a Raft consensus"
    },
    
    # --- DESIGN & PRODUCT ---
    "Figma/Sketch": {
        "difficulty": 4, "avg_learning_months": 1, "decay_rate": "Medium",
        "course": "Figma Youtube Channel", "project": "High-fidelity Prototype"
    },
    "Visual Design": {
        "difficulty": 6, "avg_learning_months": 3, "decay_rate": "Low",
        "course": "Refactoring UI", "project": "Redesign a Popular App"
    },
    "User Research": {
        "difficulty": 5, "avg_learning_months": 2, "decay_rate": "Low",
        "course": "Nielsen Norman Group", "project": "User Interview Study"
    },
    "Interaction Design": {
        "difficulty": 6, "avg_learning_months": 2, "decay_rate": "Low",
        "course": "Google UX Cert", "project": "Interactive Wireframes"
    },
    "UX Basics": {
        "difficulty": 4, "avg_learning_months": 1, "decay_rate": "Low",
        "course": "Laws of UX", "project": "Heuristic Evaluation"
    },
    "UX/UI Principles": {
        "difficulty": 5, "avg_learning_months": 2, "decay_rate": "Low",
        "course": "HackDesign", "project": "Design System Documentation"
    },
    "Prototyping": {
        "difficulty": 4, "avg_learning_months": 1, "decay_rate": "Medium",
        "course": "ProtoPie / Figma", "project": "Clickable MVP"
    },
    "Human Interface Guidelines": {
        "difficulty": 5, "avg_learning_months": 1, "decay_rate": "Low",
        "course": "Apple HIG Docs", "project": "iOS Compliant UI Audit"
    },
    "Product Strategy": {
        "difficulty": 7, "avg_learning_months": 2, "decay_rate": "Low",
        "course": "Reforge / Lenny's Newsletter", "project": "Product Roadmap Deck"
    },
    "Agile": {
        "difficulty": 3, "avg_learning_months": 1, "decay_rate": "Medium",
        "course": "Atlassian Agile Coach", "project": "Manage a Sprint Board"
    },
    "Scrum/Kanban": { # Implicit replacement for Agile overlaps
        "difficulty": 3, "avg_learning_months": 1, "decay_rate": "Medium",
        "course": "Scrum Guide", "project": "Daily Standup Sim"
    },
    "Project Management": {
        "difficulty": 5, "avg_learning_months": 2, "decay_rate": "Low",
        "course": "Google PM Cert", "project": "Project Charter & Gantt"
    },
    "Risk Management": {
        "difficulty": 6, "avg_learning_months": 1, "decay_rate": "Low",
        "course": "PMI-RMP Basics", "project": "Risk Register Creation"
    },
    # --- BUSINESS & SOFT SKILLS ---
    "Communication": {
        "difficulty": 5, "avg_learning_months": 3, "decay_rate": "Low",
        "course": "Toastmasters / Dale Carnegie", "project": "Public Tech Talk"
    },
    "Negotiation": {
        "difficulty": 5, "avg_learning_months": 1, "decay_rate": "Low",
        "course": "Never Split the Difference", "project": "Mock Salary Negotiation"
    },
    "Stakeholder Mgmt": {
        "difficulty": 6, "avg_learning_months": 2, "decay_rate": "Low",
        "course": "HBR Guides", "project": "Stakeholder Map Analysis"
    },
    "Prioritization": {
        "difficulty": 5, "avg_learning_months": 1, "decay_rate": "Low",
        "course": "Eisenhower Matrix Methods", "project": "Product Backlog Grooming"
    },
    "Requirements Gathering": {
        "difficulty": 5, "avg_learning_months": 1, "decay_rate": "Low",
        "course": "BABOK Guide", "project": "Write a PRD"
    },
    "Process Modelling": {
        "difficulty": 5, "avg_learning_months": 1, "decay_rate": "Low",
        "course": "BPMN 2.0 Poster", "project": "Map a Login Flow"
    },
    "Research Methodology": {
        "difficulty": 6, "avg_learning_months": 2, "decay_rate": "Low",
        "course": "Coursera Research Methods", "project": "Literature Review"
    },
    "Paper Writing": {
        "difficulty": 7, "avg_learning_months": 3, "decay_rate": "Low",
        "course": "Writing in the Sciences (Stanford)", "project": "Draft a Conference Paper"
    },
    "Creative Writing": {
        "difficulty": 5, "avg_learning_months": 3, "decay_rate": "Low",
        "course": "MasterClass Writing", "project": "Write Short Sci-Fi Stories"
    },
    "Copywriting": {
        "difficulty": 5, "avg_learning_months": 2, "decay_rate": "Medium",
        "course": "Copyhackers", "project": "Landing Page Copy"
    },
    "Technical Writing": {
        "difficulty": 5, "avg_learning_months": 2, "decay_rate": "Low",
        "course": "Google Tech Writing", "project": "API Documentation"
    },
    
    # --- MARKETING & SALES ---
    "SEO/SEM": {
        "difficulty": 4, "avg_learning_months": 1, "decay_rate": "High",
        "course": "Google Digital Garage", "project": "Blog SEO Optimization"
    },
    "Content Strategy": {
        "difficulty": 5, "avg_learning_months": 2, "decay_rate": "Medium",
        "course": "HubSpot Academy", "project": "Content Calendar 3-Month"
    },
    "Social Media Algorithms": {
        "difficulty": 4, "avg_learning_months": 1, "decay_rate": "Extreme",
        "course": "Hootsuite Academy", "project": "Grow a niche account"
    },
    "CRM Tools": {
        "difficulty": 3, "avg_learning_months": 1, "decay_rate": "Medium",
        "course": "Salesforce Trailhead", "project": "Setup Sales Pipeline"
    },
    "Lead Generation": {
        "difficulty": 5, "avg_learning_months": 2, "decay_rate": "Medium",
        "course": "LinkedIn Learning Sales", "project": "Cold Email Campaign"
    },
    "Product Knowledge": {
        "difficulty": 3, "avg_learning_months": 1, "decay_rate": "Medium",
        "course": "Internal Wikis / Hands-on", "project": "Create a Spec Sheet"
    },
    
    # --- DOMAIN SPECIFIC ---
    "Financial Modeling": {
        "difficulty": 8, "avg_learning_months": 3, "decay_rate": "Low",
        "course": "Wall Street Prep", "project": "DCF Valuation Model"
    },
    "Accounting": {
        "difficulty": 6, "avg_learning_months": 3, "decay_rate": "Low",
        "course": "ACCA / CPA Basics", "project": "Read a Balance Sheet"
    },
    "Valuation": {
        "difficulty": 7, "avg_learning_months": 2, "decay_rate": "Low",
        "course": "Aswath Damodaran YT", "project": "Company Equity Value"
    },
    "Corporate Law Basics": {
        "difficulty": 7, "avg_learning_months": 3, "decay_rate": "Low",
        "course": "Coursera Corporate Law", "project": "Contract Review Sim"
    },
    "Cost Management": {
        "difficulty": 6, "avg_learning_months": 2, "decay_rate": "Low",
        "course": "AWS Cost Explorer Docs", "project": "Cloud Budget Forecast"
    },
    "CAD Design": {
        "difficulty": 7, "avg_learning_months": 3, "decay_rate": "Low",
        "course": "SolidWorks Tutorials", "project": "3D Print Phone Stand"
    },
    "Thermodynamics": {
        "difficulty": 8, "avg_learning_months": 4, "decay_rate": "Low",
        "course": "MIT OpenCourseWare", "project": "Heat Engine Simulation"
    },
    "Materials Science": {
        "difficulty": 7, "avg_learning_months": 3, "decay_rate": "Low",
        "course": "Material Science 101", "project": "Stress-Strain Analysis"
    },
    "Manufacturing Processes": {
        "difficulty": 6, "avg_learning_months": 3, "decay_rate": "Medium",
        "course": "Manufacturing Engineering", "project": "Process Flow Diagram"
    },
    "Adobe Creative Suite": {
        "difficulty": 6, "avg_learning_months": 3, "decay_rate": "Medium",
        "course": "Adobe Classroom", "project": "Brand Identity Kit"
    },
    "Typography": {
        "difficulty": 5, "avg_learning_months": 1, "decay_rate": "Low",
        "course": "Thinking with Type", "project": "Font Pairing Guide"
    },
    "Branding": {
        "difficulty": 6, "avg_learning_months": 2, "decay_rate": "Low",
        "course": "The Brand Gap", "project": "Brand Style Guide"
    },
    "Layout Design": {
        "difficulty": 5, "avg_learning_months": 1, "decay_rate": "Low",
        "course": "Grid Systems (Book)", "project": "Magazine Spread"
    },
    "Animation": {
        "difficulty": 7, "avg_learning_months": 3, "decay_rate": "Medium",
        "course": "Animator's Survival Kit", "project": "10s Motion Graphic"
    },
    
    # --- TOOLS & BASICS ---
    "Git": {
        "difficulty": 4, "avg_learning_months": 1, "decay_rate": "Low",
        "course": "Pro Git Book", "project": "Contribute a PR to Open Source"
    },
    "Excel/Sheets": {
        "difficulty": 3, "avg_learning_months": 1, "decay_rate": "Medium",
        "course": "Excel exposure", "project": "Expense Tracker Dashboard"
    },
    "Performance Optimization": {
        "difficulty": 7, "avg_learning_months": 2, "decay_rate": "Medium",
        "course": "Web Performance Stats", "project": "Improve Lighthouse Score"
    },
    "Web Performance": {
        "difficulty": 7, "avg_learning_months": 2, "decay_rate": "Medium",
        "course": "Web.dev Learn", "project": "Optimize Core Web Vitals"
    },
    "Responsiveness": {
        "difficulty": 4, "avg_learning_months": 1, "decay_rate": "Medium",
        "course": "CSS Tricks Flex/Grid", "project": "Mobile-first Retrofit"
    },
    "DevOps Basics": {
        "difficulty": 5, "avg_learning_months": 2, "decay_rate": "Medium",
        "course": "The Phoenix Project (Book)", "project": "Automate a simple task"
    },
    "System Design": {
        "difficulty": 8, "avg_learning_months": 3, "decay_rate": "Low",
        "course": "System Design Primer", "project": "Design Twitter Arch"
    },
    "Software Architecture Basics": {
        "difficulty": 7, "avg_learning_months": 2, "decay_rate": "Low",
        "course": "Clean Architecture", "project": "Refactor Legacy Code"
    },
    "Smart Contracts": {
        "difficulty": 8, "avg_learning_months": 2, "decay_rate": "High",
        "course": "CryptoZombies", "project": "Secure Token Contract"
    },
    "Xcode": {
        "difficulty": 5, "avg_learning_months": 2, "decay_rate": "Medium",
        "course": "iOS App Dev Tutorials", "project": "Debug a Crash"
    },
    "Core Data": {
        "difficulty": 7, "avg_learning_months": 2, "decay_rate": "Low",
        "course": "RayWenderlich Core Data", "project": "Offline-first App"
    },
    "Control Theory": {
        "difficulty": 9, "avg_learning_months": 4, "decay_rate": "Low",
        "course": "Brian Douglas (YouTube)", "project": "PID Controller Sim"
    },
    "API Integration": {
        "difficulty": 4, "avg_learning_months": 1, "decay_rate": "Medium",
        "course": "Postman Academy", "project": "Weather Dashboard"
    },
    "Prompt Engineering": {
        "difficulty": 4, "avg_learning_months": 1, "decay_rate": "Extreme",
        "course": "LearnPrompting.org", "project": "Build an AI Agent"
    },
    
    # --- FOUNDATIONAL & MISSING BASICS ---
    "Computer Science Basics": {
        "difficulty": 4, "avg_learning_months": 2, "decay_rate": "Low",
        "course": "CS50 (Harvard)", "project": "Build a CLI Tool"
    },
    "Web Basics": {
        "difficulty": 3, "avg_learning_months": 1, "decay_rate": "Low",
        "course": "How the Internet Works (Video)", "project": "Deploy a static site"
    },
    "Design Basics": {
        "difficulty": 3, "avg_learning_months": 1, "decay_rate": "Low",
        "course": "The Non-Designer's Design Book", "project": "Critique 3 websites"
    },
    "Business Basics": {
        "difficulty": 4, "avg_learning_months": 1, "decay_rate": "Low",
        "course": "The Personal MBA", "project": "Analyze a Business Model"
    },
    "Project Management Basics": {
        "difficulty": 4, "avg_learning_months": 1, "decay_rate": "Low",
        "course": "Google PM Cert (Intro)", "project": "Plan a Birthday Party (Gantt)"
    },
    "Blockchain Basics": {
        "difficulty": 6, "avg_learning_months": 1, "decay_rate": "Medium",
        "course": "Blockchain Revolution", "project": "Write a Whitepaper summary"
    },
    "Generative AI Basics": {
        "difficulty": 5, "avg_learning_months": 1, "decay_rate": "Extreme",
        "course": "Intro to GenAI (Google)", "project": "Generate Images/Text with API"
    },
    "Presentation": {
        "difficulty": 5, "avg_learning_months": 1, "decay_rate": "Low",
        "course": "TED Talks Analysis", "project": "Record a 5-min Pitch"
    },
    "Report Writing": {
        "difficulty": 4, "avg_learning_months": 1, "decay_rate": "Low",
        "course": "Technical Writing One", "project": "Summarize a GitHub Repo"
    },
    "Risk Analysis": {
        "difficulty": 6, "avg_learning_months": 1, "decay_rate": "Low",
        "course": "Risk Management Fundamentals", "project": "SWOT Analysis"
    },
    "Scripting": {
        "difficulty": 4, "avg_learning_months": 1, "decay_rate": "Medium",
        "course": "Bash Guide for Beginners", "project": "Automate File Backup"
    },
    "Testing": {
        "difficulty": 5, "avg_learning_months": 1, "decay_rate": "Medium",
        "course": "Udacity Software Testing", "project": "Write Unit Tests for Calculator"
    },
    "Experiment Design": {
        "difficulty": 7, "avg_learning_months": 2, "decay_rate": "Low",
        "course": "Designing Experiments (Coursera)", "project": "Plan an A/B Test"
    }
}

# Helper to avoid key errors
def get_skill_detail(skill_name):
    # Normalize fallback
    return SKILL_DETAILS.get(skill_name, {
        "difficulty": 5,
        "avg_learning_months": 2,
        "decay_rate": "Medium",
        "course": "Official Documentation",
        "project": f"Build a prototype using {skill_name}"
    })


def hydrate_from_data_layer() -> bool:
    """Load canonical DB into module-level legacy structures for existing engines."""
    try:
        from data_layer.legacy_adapter import (
            database_is_seeded,
            get_career_database,
            get_skill_details,
        )

        if not database_is_seeded():
            return False
        global CAREER_DATABASE, SKILL_DETAILS
        CAREER_DATABASE = get_career_database()
        SKILL_DETAILS = get_skill_details()
        return True
    except Exception:
        return False