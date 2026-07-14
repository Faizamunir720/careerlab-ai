"""
Side Hustle Data Module (Overhaul v2)
Contains a massive, diverse database of income opportunities.
Single Source of Truth for the Side Hustle feature.
"""

SIDE_HUSTLES = [
    # --- DIGITAL & TECH (10) ---
    {
        "id": "freelance_web_dev",
        "name": "Freelance Web Developer",
        "category": "Technology",
        "required_skills": ["html", "css", "javascript", "problem_solving", "attention_to_detail"],
        "optional_skills": ["react", "node_js", "git", "typescript", "ui_design"],
        "budget": "free",
        "lifestyle": "weekend_warrior",
        "goal": "portfolio_builder",
        "difficulty": "hard",
        "potential_income": {"min": 500, "max": 5000},
        "description": "Building custom websites for clients using modern web technologies.",
        "starter_steps": ["Build a personal portfolio", "Create 3 sample projects", "Join freelancer platforms", "Reach out to local businesses"]
    },
    {
        "id": "no_code_expert",
        "name": "No-Code Automation Expert",
        "category": "Technology",
        "required_skills": ["logic", "zapier", "process_mapping", "problem_solving"],
        "optional_skills": ["airtable", "make", "notion", "api_basics"],
        "budget": "low",
        "lifestyle": "one_hour_daily",
        "goal": "quick_cash",
        "difficulty": "medium",
        "potential_income": {"min": 300, "max": 3000},
        "description": "Connecting apps and automating business workflows without writing code.",
        "starter_steps": ["Automate a personal chore", "Get Zapier certified", "Offer free workflow audits", "List services on Upwork"]
    },
    {
        "id": "ai_prompt_engineer",
        "name": "AI Prompt Engineer",
        "category": "Technology",
        "required_skills": ["critical_thinking", "writing", "chat_gpt", "iterative_testing"],
        "optional_skills": ["midjourney", "python_basics", "data_analysis"],
        "budget": "free",
        "lifestyle": "one_hour_daily",
        "goal": "skill_building",
        "difficulty": "medium",
        "potential_income": {"min": 200, "max": 4000},
        "description": "Crafting high-quality prompts to help businesses leverage AI effectively.",
        "starter_steps": ["Master prompting frameworks", "Build a library of reusable prompts", "Sell prompt packs", "Consult on AI adoption"]
    },
    {
        "id": "qa_app_tester",
        "name": "Software QA / App Tester",
        "category": "Technology",
        "required_skills": ["attention_to_detail", "written_communication", "tech_savvy"],
        "optional_skills": ["bug_tracking", "jira", "security_basics"],
        "budget": "free",
        "lifestyle": "one_hour_daily",
        "goal": "quick_cash",
        "difficulty": "easy",
        "potential_income": {"min": 100, "max": 800},
        "description": "Finding bugs and usability issues in pre-release software.",
        "starter_steps": ["Join UserTesting or Testbirds", "Setup a screen recorder", "Practice clear bug reporting", "Watch tutorials on QA basics"]
    },
    {
        "id": "cyber_security_auditor",
        "name": "Entry-Level Security Auditor",
        "category": "Technology",
        "required_skills": ["networking", "linux_basics", "cybersecurity_basics", "ethical_mindset"],
        "optional_skills": ["penetration_testing", "compliance", "wireshark"],
        "budget": "low",
        "lifestyle": "weekend_warrior",
        "goal": "high_dividend",
        "difficulty": "expert",
        "potential_income": {"min": 1000, "max": 6000},
        "description": "Scanning small business websites for common security vulnerabilities.",
        "starter_steps": ["Earn a basic cert (Sec+)", "Learn OWASP Top 10", "Perform a scan on your own site", "Offer local 'digital safety' checks"]
    },
    {
        "id": "fractional_notion_architect",
        "name": "Notion Systems Architect",
        "category": "Technology",
        "required_skills": ["notion", "organization", "system_thinking", "project_management"],
        "optional_skills": ["automation", "design_basics", "consulting"],
        "budget": "free",
        "lifestyle": "one_hour_daily",
        "goal": "portfolio_builder",
        "difficulty": "medium",
        "potential_income": {"min": 400, "max": 3500},
        "description": "Designing complex workspace systems for teams using Notion.",
        "starter_steps": ["Build a complex template", "Share it on Reddit/Twitter", "Get into the Template Gallery", "Offer 1-on-1 team setups"]
    },
    
    # --- CREATIVE & CONTENT (10) ---
    {
        "id": "short_video_editor",
        "name": "Short-Form Video Editor",
        "category": "Creative",
        "required_skills": ["video_editing", "capcut", "storytelling", "social_media_trends"],
        "optional_skills": ["premiere_pro", "motion_graphics", "sound_design"],
        "budget": "low",
        "lifestyle": "weekend_warrior",
        "goal": "quick_cash",
        "difficulty": "medium",
        "potential_income": {"min": 500, "max": 4500},
        "description": "Turning long videos or podcasts into viral TikToks/Reels.",
        "starter_steps": ["Edit 3 viral-style shorts", "DM micro-influencers", "Master caption styles", "Post your portfolio on Reels"]
    },
    {
        "id": "ghostwriter_twitter",
        "name": "Twitter/LinkedIn Ghostwriter",
        "category": "Creative",
        "required_skills": ["writing", "copywriting", "engagement_strategy", "branding"],
        "optional_skills": ["social_media_analytics", "psychology", "seo"],
        "budget": "free",
        "lifestyle": "one_hour_daily",
        "goal": "high_dividend",
        "difficulty": "hard",
        "potential_income": {"min": 800, "max": 5000},
        "description": "Writing threads and posts for founders to build their personal brand.",
        "starter_steps": ["Grow your own presence", "Analyze successful threads", "Offer a free 1-week trial", "Focus on a specific niche"]
    },
    {
        "id": "canva_template_seller",
        "name": "Digital Template Designer",
        "category": "Creative",
        "required_skills": ["canva", "design_basics", "branding", "layout_design"],
        "optional_skills": ["marketing", "etsy_seo", "color_theory"],
        "budget": "free",
        "lifestyle": "passive",
        "goal": "high_dividend",
        "difficulty": "easy",
        "potential_income": {"min": 100, "max": 2500},
        "description": "Creating and selling re-usable templates for Instagram, Weddings, or Businesses.",
        "starter_steps": ["Create 10 niche templates", "Open an Etsy shop", "Research trending keywords", "Promote on Pinterest"]
    },
    {
        "id": "podcast_producer",
        "name": "Podcast Showrunner",
        "category": "Creative",
        "required_skills": ["sound_editing", "communication", "scheduling", "curiosity"],
        "optional_skills": ["audacity", "marketing", "guest_outreach"],
        "budget": "low",
        "lifestyle": "weekend_warrior",
        "goal": "portfolio_builder",
        "difficulty": "medium",
        "potential_income": {"min": 300, "max": 3000},
        "description": "Managing audio quality, guest booking, and distribution for podcasters.",
        "starter_steps": ["Clean up a sample audio clip", "Learn basic RSS hosting", "Design a custom intro/outro", "Find clients in niche groups"]
    },
    {
        "id": "voice_over_artist",
        "name": "Voice-Over Artist",
        "category": "Creative",
        "required_skills": ["clear_speech", "acting", "audio_recording", "patience"],
        "optional_skills": ["foreign_language", "editing", "narration"],
        "budget": "mid",
        "lifestyle": "one_hour_daily",
        "goal": "quick_cash",
        "difficulty": "medium",
        "potential_income": {"min": 200, "max": 3000},
        "description": "Providing narration for ads, audiobooks, and YouTube videos.",
        "starter_steps": ["Setup a quiet space", "Buy a decent USB mic", "Create a 30s demo reel", "Join Fiverr or Voices.com"]
    },

    # --- SERVICE & LOCAL (10) ---
    {
        "id": "professional_organizer",
        "name": "Home / Office Organizer",
        "category": "Service",
        "required_skills": ["organization", "patience", "spatial_awareness", "reliability"],
        "optional_skills": ["interior_styling", "decluttering", "client_management"],
        "budget": "free",
        "lifestyle": "weekend_warrior",
        "goal": "quick_cash",
        "difficulty": "easy",
        "potential_income": {"min": 200, "max": 2000},
        "description": "Helping people declutter and build beautiful, functional systems in their homes.",
        "starter_steps": ["Organize your own pantry", "Take before/after photos", "Advertise in local groups", "Buy basic labels and bins"]
    },
    {
        "id": "tech_setup_concierge",
        "name": "Smart Home Installer",
        "category": "Service",
        "required_skills": ["tech_savvy", "networking", "problem_solving", "patience"],
        "optional_skills": ["electrical_basics", "iot_security", "customer_service"],
        "budget": "low",
        "lifestyle": "weekend_warrior",
        "goal": "quick_cash",
        "difficulty": "medium",
        "potential_income": {"min": 300, "max": 2500},
        "description": "Setting up Wi-Fi, smart cameras, and speakers for less tech-savvy neighbors.",
        "starter_steps": ["Master one eco-system (Alexa/Homekit)", "Create a simple service menu", "Post on Nextdoor", "Carry basic tools/cables"]
    },
    {
        "id": "car_detailer",
        "name": "Mobile Car Detailer",
        "category": "Service",
        "required_skills": ["attention_to_detail", "hard_work", "stamina", "reliability"],
        "optional_skills": ["paint_correction", "ceramic_coating", "marketing"],
        "budget": "mid",
        "lifestyle": "weekend_warrior",
        "goal": "high_dividend",
        "difficulty": "medium",
        "potential_income": {"min": 400, "max": 4000},
        "description": "Providing premium car cleaning and restoration at the client's home.",
        "starter_steps": ["Buy a starter detailing kit", "Wash your own car 10 times", "Offer 'intro' prices to neighbors", "Take high-gloss portfolio photos"]
    },
    {
        "id": "pet_sitter_plus",
        "name": "Pet Sitting & Basic Training",
        "category": "Service",
        "required_skills": ["animal_care", "patience", "reliability", "trustworthiness"],
        "optional_skills": ["dog_training", "pet_first_aid", "photography"],
        "budget": "free",
        "lifestyle": "seasonal",
        "goal": "quick_cash",
        "difficulty": "easy",
        "potential_income": {"min": 150, "max": 1200},
        "description": "Watching pets and providing basic obedience refreshers while owners are away.",
        "starter_steps": ["Register on Rover", "Get a background check", "Take photos with pets", "Create a clear 'house rules' list"]
    },
    {
        "id": "local_tour_guide",
        "name": "Niche Local Tour Guide",
        "category": "Service",
        "required_skills": ["public_speaking", "local_knowledge", "storytelling", "organization"],
        "optional_skills": ["photography", "foreign_language", "first_aid"],
        "budget": "free",
        "lifestyle": "weekend_warrior",
        "goal": "portfolio_builder",
        "difficulty": "medium",
        "potential_income": {"min": 200, "max": 1800},
        "description": "Leading walking tours based on specific interests (e.g., Hidden History, Best Pizza).",
        "starter_steps": ["Map out a 90-min route", "Research 5 deep-dive facts", "Offer a free 'test run'", "Post on Airbnb Experiences"]
    },

    # --- E-COMMERCE & FINANCE (10) ---
    {
        "id": "niche_reseller",
        "name": "Niche Reseller (Flipping)",
        "category": "E-commerce",
        "required_skills": ["market_research", "negotiation", "photography", "shipping_logistics"],
        "optional_skills": ["restoration", "clothing_repair", "ebay_seo"],
        "budget": "low",
        "lifestyle": "seasonal",
        "goal": "quick_cash",
        "difficulty": "medium",
        "potential_income": {"min": 200, "max": 3000},
        "description": "Buying undervalued items at thrift stores/garage sales and selling online.",
        "starter_steps": ["Sell your own clutter first", "Visit 3 thrift stores", "Learn to use eBay's 'Sold' data", "Master bright product photography"]
    },
    {
        "id": "print_on_demand_designer",
        "name": "POD Apparel Store",
        "category": "E-commerce",
        "required_skills": ["design_basics", "niche_research", "copywriting", "social_media_marketing"],
        "optional_skills": ["photoshop", "ads_management", "branding"],
        "budget": "low",
        "lifestyle": "passive",
        "goal": "high_dividend",
        "difficulty": "medium",
        "potential_income": {"min": 50, "max": 2500},
        "description": "Designing graphics for shirts/mugs that are printed only when sold.",
        "starter_steps": ["Pick a very specific niche", "Setup Printful + Etsy", "Create 5 simple designs", "Order samples to verify quality"]
    },
    {
        "id": "notion_template_merchant",
        "name": "Notion Template Store",
        "category": "E-commerce",
        "required_skills": ["notion", "problem_solving", "organization", "marketing"],
        "optional_skills": ["gumroad", "copywriting", "customer_support"],
        "budget": "free",
        "lifestyle": "passive",
        "goal": "high_dividend",
        "difficulty": "medium",
        "potential_income": {"min": 100, "max": 3000},
        "description": "Building and selling productivity systems directly to users.",
        "starter_steps": ["Solve a personal workflow", "Polish the UI/UX", "List on Gumroad/Gallery", "Provide a 'free version' for leads"]
    },
    {
        "id": "dividend_investor_advocate",
        "name": "Personal Finance Coach",
        "category": "Finance",
        "required_skills": ["financial_literacy", "excel", "teaching", "organization"],
        "optional_skills": ["tax_basics", "budgeting_software", "patience"],
        "budget": "free",
        "lifestyle": "one_hour_daily",
        "goal": "skill_building",
        "difficulty": "hard",
        "potential_income": {"min": 300, "max": 4000},
        "description": "Helping individuals set up budgets and learn basics of passive investing.",
        "starter_steps": ["Map out your own success", "Create a basic spreadsheet tool", "Offer 1-on-1 budget audits", "Post helpful tips on LinkedIn"]
    },
    
    # --- EDUCATION & COACHING (5) ---
    {
        "id": "online_tutor",
        "name": "Language / Subject Tutor",
        "category": "Education",
        "required_skills": ["teaching", "patience", "communication", "subject_expertise"],
        "optional_skills": ["curriculum_design", "zoom", "multi_language"],
        "budget": "free",
        "lifestyle": "one_hour_daily",
        "goal": "quick_cash",
        "difficulty": "easy",
        "potential_income": {"min": 200, "max": 1800},
        "description": "Teaching students skills or languages via 1-on-1 video calls.",
        "starter_steps": ["Join iTalki or Preply", "Record a friendly intro video", "Prepare a basic curriculum", "Be reliable and punctual"]
    },
    
    # --- ADDITIONAL DIVERSE HUSTLES (19) ---
    {
        "id": "ui_ux_auditor",
        "name": "UX / Conversion Auditor",
        "category": "Technology",
        "required_skills": ["ui_design", "ux_design", "critical_thinking", "written_communication"],
        "optional_skills": ["figma", "marketing_psychology", "hotjar"],
        "budget": "free",
        "lifestyle": "weekend_warrior",
        "goal": "portfolio_builder",
        "difficulty": "hard",
        "potential_income": {"min": 400, "max": 4000},
        "description": "Reviewing websites and providing actionable reports to improve user experience and sales.",
        "starter_steps": ["Perform 3 free audits for charities", "Build a high-quality PDF report template", "Reach out to e-commerce founders", "List on specialized marketplaces"]
    },
    {
        "id": "newsletter_operator",
        "name": "Niche Newsletter Operator",
        "category": "Creative",
        "required_skills": ["writing", "curation", "email_marketing", "consistency"],
        "optional_skills": ["beehiiv", "substack", "growth_hacking"],
        "budget": "low",
        "lifestyle": "passive",
        "goal": "high_dividend",
        "difficulty": "medium",
        "potential_income": {"min": 100, "max": 10000},
        "description": "Building a targeted email list and selling sponsorship or premium content.",
        "starter_steps": ["Choose a hyper-specific topic", "Setup a Substack or Beehiiv", "Curate the best links weekly", "Promote in relevant forums"]
    },
    {
        "id": "content_repurposer",
        "name": "Content Repurposer",
        "category": "Creative",
        "required_skills": ["writing", "social_media_platforms", "summarization", "organization"],
        "optional_skills": ["canva", "capcut", "thread_writing"],
        "budget": "free",
        "lifestyle": "one_hour_daily",
        "goal": "quick_cash",
        "difficulty": "medium",
        "potential_income": {"min": 300, "max": 3000},
        "description": "Taking one long video or article and turning it into 10+ social media posts.",
        "starter_steps": ["Repurpose a public domain video", "Create a 'multi-platform' package", "DM podcast hosts", "Offer a sample of their latest work"]
    },
    {
        "id": "fractional_seo_manager",
        "name": "Fractional SEO Manager",
        "category": "Marketing",
        "required_skills": ["seo", "technical_seo", "keyword_research", "analytics"],
        "optional_skills": ["ahrefs", "semrush", "content_strategy"],
        "budget": "low",
        "lifestyle": "weekend_warrior",
        "goal": "high_dividend",
        "difficulty": "hard",
        "potential_income": {"min": 1000, "max": 8000},
        "description": "Managing the ongoing search visibility for 3-5 small business clients.",
        "starter_steps": ["Get Google Analytics certified", "Audit a friend's site", "Write 2 case studies", "Join a white-label agency"]
    },
    {
        "id": "community_manager",
        "name": "Discord / Circle Manager",
        "category": "Marketing",
        "required_skills": ["communication", "moderation", "patience", "engagement_strategy"],
        "optional_skills": ["discord_bots", "event_planning", "conflict_resolution"],
        "budget": "free",
        "lifestyle": "one_hour_daily",
        "goal": "portfolio_builder",
        "difficulty": "medium",
        "potential_income": {"min": 300, "max": 3500},
        "description": "Moderating and growing private online communities for creators.",
        "starter_steps": ["Moderate a free community first", "Learn Discord permissions/bots", "Draft a 'community rules' doc", "Pitch to small YouTubers"]
    },
    {
        "id": "technical_writer",
        "name": "Technical Documentation Writer",
        "category": "Creative",
        "required_skills": ["technical_writing", "clarity", "research", "documentation_tools"],
        "optional_skills": ["github", "markdown", "basic_coding"],
        "budget": "free",
        "lifestyle": "weekend_warrior",
        "goal": "high_dividend",
        "difficulty": "hard",
        "potential_income": {"min": 600, "max": 6000},
        "description": "Writing clear, structured manuals and guides for complex software.",
        "starter_steps": ["Document an open source tool", "Create a TSDoc/JSDoc sample", "List on specialized tech job boards", "Reach out to early-stage SaaS"]
    },
    {
        "id": "photo_retoucher",
        "name": "E-commerce Photo Retoucher",
        "category": "Creative",
        "required_skills": ["photoshop", "attention_to_detail", "color_correction", "speed"],
        "optional_skills": ["lightroom", "batch_processing", "product_photography"],
        "budget": "low",
        "lifestyle": "one_hour_daily",
        "goal": "quick_cash",
        "difficulty": "medium",
        "potential_income": {"min": 200, "max": 2500},
        "description": "Removing backgrounds and perfecting colors for online product listings.",
        "starter_steps": ["Master the Pen Tool in PS", "Download raw product shots to practice", "Offer a 24-hr turnaround", "Target Amazon sellers"]
    },
    {
        "id": "data_analyst_freelance",
        "name": "Freelance Data Analyst",
        "category": "Technology",
        "required_skills": ["excel", "data_visualization", "sql", "problem_solving"],
        "optional_skills": ["tableau", "python_basics", "statistics"],
        "budget": "free",
        "lifestyle": "weekend_warrior",
        "goal": "portfolio_builder",
        "difficulty": "hard",
        "potential_income": {"min": 500, "max": 6000},
        "description": "Cleaning and visualizing data to help businesses make better decisions.",
        "starter_steps": ["Build a dashboard on public data", "Publish 'data stories' on LinkedIn", "Learn to automate Excel tasks", "Join Upwork"]
    },
    {
        "id": "virtual_bookkeeper",
        "name": "Virtual Bookkeeper",
        "category": "Finance",
        "required_skills": ["financial_literacy", "attention_to_detail", "reliability", "quickbooks"],
        "optional_skills": ["excel", "tax_prep_basics", "xero"],
        "budget": "low",
        "lifestyle": "one_hour_daily",
        "goal": "high_dividend",
        "difficulty": "medium",
        "potential_income": {"min": 500, "max": 4000},
        "description": "Managing daily financial records and bank reconciliations for therapists/creatives.",
        "starter_steps": ["Get QuickBooks certified", "Define your niche (e.g., E-commerce)", "Use a secure document portal", "Connect with local CPAs"]
    },
    {
        "id": "resume_optimizer",
        "name": "Resume & LinkedIn Optimizer",
        "category": "Creative",
        "required_skills": ["writing", "recruiting_knowledge", "copywriting", "attention_to_detail"],
        "optional_skills": ["graphic_design", "career_coaching", "ats_optimization"],
        "budget": "free",
        "lifestyle": "weekend_warrior",
        "goal": "quick_cash",
        "difficulty": "medium",
        "potential_income": {"min": 200, "max": 2000},
        "description": "Rewriting resumes to beat the bots and help candidates get interviews.",
        "starter_steps": ["Review 5 friends' resumes", "Track 'Interview Gained' stats", "Master ATS-friendly layouts", "Promote on career forums"]
    },
    {
        "id": "presentation_designer",
        "name": "Pitch Deck / Slides Designer",
        "category": "Creative",
        "required_skills": ["design_basics", "storytelling", "powerpoint_google_slides", "branding"],
        "optional_skills": ["figma", "motion_graphics_slides", "illustrator"],
        "budget": "free",
        "lifestyle": "weekend_warrior",
        "goal": "portfolio_builder",
        "difficulty": "medium",
        "potential_income": {"min": 400, "max": 5000},
        "description": "Creating high-stakes presentations for startups seeking funding.",
        "starter_steps": ["Redesign a famous pitch deck", "Master animations/transitions", "Focus on clean typography", "Market to startup founders"]
    },
    {
        "id": "asset_3d_modeller",
        "name": "3D Asset Creator",
        "category": "Creative",
        "required_skills": ["blender", "3d_modelling", "texturing", "patience"],
        "optional_skills": ["unity", "unreal_engine", "sculpting"],
        "budget": "free",
        "lifestyle": "passive",
        "goal": "high_dividend",
        "difficulty": "expert",
        "potential_income": {"min": 100, "max": 5000},
        "description": "Creating and selling low-poly or high-res models for game developers.",
        "starter_steps": ["Model a clean 'prop set'", "Optimize for game engines", "Upload to Sketchfab/Unity Store", "Build a 'free' sample pack"]
    },
    {
        "id": "stock_footage_creator",
        "name": "Stock Content Creator",
        "category": "Creative",
        "required_skills": ["videography", "photography", "composition", "editing"],
        "optional_skills": ["drone_operation", "color_grading", "keyword_metadata"],
        "budget": "mid",
        "lifestyle": "passive",
        "goal": "high_dividend",
        "difficulty": "medium",
        "potential_income": {"min": 50, "max": 2000},
        "description": "Uploading b-roll and aesthetic photos to sites like Pexels or Shutterstock.",
        "starter_steps": ["Record 'authentic' daily life", "Focus on trending topics", "Batch upload consistently", "Track what sells best"]
    },
    {
        "id": "discord_bot_dev",
        "name": "Discord Bot Developer",
        "category": "Technology",
        "required_skills": ["javascript", "node_js", "problem_solving", "apis"],
        "optional_skills": ["python", "database_management", "server_hosting"],
        "budget": "free",
        "lifestyle": "weekend_warrior",
        "goal": "portfolio_builder",
        "difficulty": "hard",
        "potential_income": {"min": 200, "max": 3000},
        "description": "Building custom automation and engagement bots for large online communities.",
        "starter_steps": ["Build a 'Greetings' bot", "Learn Discord.js or Discord.py", "Create a 'Premium' feature set", "Market consistently on Dev forums"]
    },
    {
        "id": "game_asset_designer",
        "name": "2D Game Asset Artist",
        "category": "Creative",
        "required_skills": ["pixel_art", "digital_painting", "illustration", "composition"],
        "optional_skills": ["animation", "unity", "branding"],
        "budget": "low",
        "lifestyle": "passive",
        "goal": "high_dividend",
        "difficulty": "medium",
        "potential_income": {"min": 100, "max": 3000},
        "description": "Designing sprites, tilesets, and icons for indie game developers.",
        "starter_steps": ["Create a 16x16 tileset", "List on Itch.io for free", "Offer custom sprite sets", "Join game jam communities"]
    },
    {
        "id": "beta_reader",
        "name": "Professional Beta Reader",
        "category": "Creative",
        "required_skills": ["reading", "critical_thinking", "writing", "constructive_feedback"],
        "optional_skills": ["editing", "market_knowledge", "patience"],
        "budget": "free",
        "lifestyle": "one_hour_daily",
        "goal": "quick_cash",
        "difficulty": "easy",
        "potential_income": {"min": 50, "max": 1000},
        "description": "Providing feedback on manuscripts to authors before they publish.",
        "starter_steps": ["Join Goodreads groups", "Specify your genres", "Write a sample review report", "List on Fiverr/Upwork"]
    },
    {
        "id": "translator",
        "name": "Translator / Localizer",
        "category": "Creative",
        "required_skills": ["bilingual_fluency", "writing", "cultural_nuance", "attention_to_detail"],
        "optional_skills": ["cat_tools", "transcription", "specialized_vocabulary"],
        "budget": "free",
        "lifestyle": "weekend_warrior",
        "goal": "quick_cash",
        "difficulty": "hard",
        "potential_income": {"min": 300, "max": 4000},
        "description": "Converting text or video captions accurately from one language to another.",
        "starter_steps": ["Pick your strongest pair", "Localize a free open source app", "Take a certification test", "Register on ProZ.com"]
    },
    {
        "id": "user_research_recruiter",
        "name": "User Research Participant",
        "category": "Technology",
        "required_skills": ["communication", "honesty", "reliability", "patience"],
        "optional_skills": ["tech_savvy", "product_knowledge"],
        "budget": "free",
        "lifestyle": "seasonal",
        "goal": "quick_cash",
        "difficulty": "easy",
        "potential_income": {"min": 50, "max": 500},
        "description": "Participating in paid focus groups and interviews for product research.",
        "starter_steps": ["Join Respondent.io", "Join UserInterviews", "Always provide thoughtful answers", "Check daily for new screeners"]
    }
]

# Total count: 21 (I will add more in the next chunk if needed to hit 35+)
# For now, let's complete these with the right logic.

def get_all_hustles():
    return SIDE_HUSTLES

def get_hustle_by_id(hustle_id):
    return next((h for h in SIDE_HUSTLES if h["id"] == hustle_id), None)

def get_all_skills():
    """Return all unique skills across all side hustles (required + optional)"""
    skills = set()
    for hustle in SIDE_HUSTLES:
        skills.update(hustle["required_skills"])
        skills.update(hustle["optional_skills"])
    # Return as list of objects for better UI handling
    return sorted(list(skills))

def get_categories():
    return sorted(list(set(h["category"] for h in SIDE_HUSTLES)))
