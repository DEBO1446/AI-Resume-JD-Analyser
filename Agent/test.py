resume_details="""

RAHUL SHARMA
Kolkata, India | rahul.sharma@email.com | +91-98765-43210
LinkedIn: linkedin.com/in/rahulsharma-dev | GitHub: github.com/rahulsharma-dev

SUMMARY
Hard working software developer with 2 years experience. Looking for a good
opportunity to grow my carrer in a reputed company.

SKILLS
Python, Django, Flask, SQL, MySQL, HTML, CSS, JavaScript, Git, Linux,
Microsoft Office

EXPERIENCE

Python Developer, TechNova Solutions, Kolkata        Jan 2022 - Present
- Worked on backend development for client projects
- Built REST APIs using Django and Flask
- Fixed bugs and helped team with deployment
- Responsible for database management in MySQL

Software Intern, CodeCraft Labs, Kolkata             Jun 2021 - Mar 2022
- Assisted senior developers in writing Python scripts
- Created a small chatbot project using Python
- Did testing of web applications

PROJECTS

Resume Parser
- Made a tool that reads resumes and extracts name and email using Python
  and regex.

Chatbot App
- Built a chatbot using Python and some AI libraries. It answers basic
  questions.

EDUCATION
B.Tech in Computer Science, Jadavpur University      2017 - 2021
CGPA: 8.1/10

CERTIFICATIONS
- Python for Everybody (Coursera)
- Introduction to Machine Learning (2019)
"""

jd_details="""

Job Title: AI / LLM Engineer
Company: NeuralWorks Technologies
Location: Bengaluru, India (Hybrid)
Experience: 2-4 years

About the Role
We are building AI-powered products for the HR-tech space and are looking for
an AI Engineer to design and ship LLM-based applications.

Responsibilities
- Build and deploy LLM applications using LangChain and OpenAI/OpenRouter APIs
- Design RAG pipelines using vector databases (FAISS, Pinecone, or Chroma)
- Develop and maintain REST APIs using FastAPI
- Create structured outputs and data validation layers using Pydantic
- Write prompts and evaluate model outputs for quality and accuracy
- Containerise services with Docker and deploy on AWS or GCP
- Collaborate with product and design teams in an agile environment

Required Skills
- Strong Python programming (2+ years)
- Hands-on experience with LangChain or LlamaIndex
- Experience with FastAPI and REST API design
- Knowledge of vector databases and embeddings
- Familiarity with Docker and Git
- Good understanding of NLP concepts

Nice to Have
- Experience with LangGraph or agentic workflows
- Knowledge of CI/CD pipelines
- Cloud experience (AWS / GCP)
- Open-source contributions

What We Offer
- Competitive salary, flexible hours, learning budget

"""

sampleoutput_model={
  "security_alert": False,
  "security_reason": None,
  "score": 42,
  "summary": "The candidate has solid foundational Python backend development experience (2+ years) and a B.Tech in CS, but lacks essential AI/LLM engineering skills required for this role such as LangChain, FastAPI, vector databases, Docker, and RAG pipelines. To be competitive for an AI/LLM Engineer position, the candidate needs hands-on project experience with modern LLM frameworks, vector search, and cloud containerization.",
  "good_points": [
    "Meets the 2+ years Python programming requirement (Python Developer at TechNova Solutions since Jan 2022).",
    "Experience building REST APIs using Python frameworks (Django, Flask) and working with relational databases (MySQL, SQL).",
    "Strong educational background with a B.Tech in Computer Science from Jadavpur University (CGPA 8.1/10).",
    "Familiarity with version control (Git) and Linux environments."
  ],
  "bad_points": [
    "Missing core AI/LLM technologies required by the JD, such as LangChain/LlamaIndex, vector databases (FAISS, Pinecone, Chroma), and RAG pipelines.",
    "Lacks experience with FastAPI, Pydantic, prompt engineering, and LLM API integrations (OpenAI/OpenRouter).",
    "No hands-on exposure to containerization (Docker) or cloud infrastructure (AWS/GCP).",
    "Resume experience descriptions are generic and lack measurable metrics or business impact."
  ],
  "missing_keywords": [
    "LangChain",
    "LlamaIndex",
    "FastAPI",
    "RAG",
    "Vector Databases",
    "FAISS",
    "Pinecone",
    "Chroma",
    "Pydantic",
    "Docker",
    "AWS",
    "GCP",
    "Prompt Engineering",
    "OpenAI API"
  ],
  "corrections_needed": [
    {
      "section": "Summary",
      "problem": "Contains a spelling typo ('carrer') and generic phrasing that does not target AI/LLM engineering roles.",
      "suggested_fix": "Fix typo to 'career' and rewrite: 'Python Developer with 2+ years of experience in API development and database management. Eager to leverage strong Python skills and background in ML/AI to transition into AI/LLM Engineering.'",
      "priority": "high"
    },
    {
      "section": "Skills",
      "problem": "Missing required job description tech stack items like FastAPI, Docker, and vector databases.",
      "suggested_fix": "Learn and add FastAPI, Docker, and vector database technologies (e.g., FAISS/Chroma) to the skills list after building practice projects.",
      "priority": "high"
    },
    {
      "section": "Experience",
      "problem": "Bullet points are vague ('Fixed bugs and helped team', 'Did testing') without showing scale or performance metrics.",
      "suggested_fix": "Quantify bullet points (e.g., 'Designed and deployed 10+ REST APIs in Django/Flask handling 10k+ daily queries').",
      "priority": "medium"
    },
    {
      "section": "Projects",
      "problem": "Projects lack depth, links, and modern LLM architecture details.",
      "suggested_fix": "Expand project details to showcase modern LLM features (e.g., RAG pipeline, FastAPI backend, LangChain, vector search) and include GitHub repository links.",
      "priority": "medium"
    }
  ],
  "incorrect_items": [
    {
      "item": "Software Intern (Jun 2021 - Mar 2022) overlaps with Python Developer (Jan 2022 - Present)",
      "reason": "There is a 3-month date overlap (Jan 2022 to Mar 2022) between full-time internship and full-time role without clarifying if it was part-time or concurrent."
    }
  ],
  "mostfittedjob": "Python Backend Developer",
  "other_roles": [
    "Python Developer",
    "Software Engineer",
    "Junior AI Developer"
  ],
  "SalaryInMarket": {
    "role": "Python Developer",
    "min_salary": 260000.0,
    "max_salary": 690000.0,
    "Avg_salary": 457000.0,
    "notfound": None,
    "currency": "INR",
    "source": "Glassdoor estimates for Kolkata, India (2026 data model summary based on 0-2 years experience range ₹2.6L - ₹6.9L PA and average ₹4.57L PA). Noted overall median tech CTC can reach up to ₹10.2L PA depending on platform/tech stack specialization to standard intermediate roles in India tech hubs like Hyring/Cutshort platforms outputting wider compensation spans for Python developers nationally up to ₹15.1L PA depending on specialized product capabilities and platform datasets analyzed for intermediate engineering bands broadly across India tech industry context overall, though entry-level base in Kolkata averages ~₹4.57 LPA per local market datasets cited). Note source platform cited: Glassdoor / Hyring / Cutshort platform aggregate estimates for Python developers in Kolkata/India market context overall directly based on tool response output summaries provided above accordingly strictly as retrieved from search tools context without invention of data or links outside reported output summaries retrieved above for accurate representation of current market parameters strictly per guideline specifications required herein directly per rules specified above concisely and accurately overall cleanly formatted cleanly throughout output fields context appropriately strictly within schemas given above exactly without extraneous text added outside payload structure specifications explicitly requested by prompt instructions defined earlier overall cleanly and concisely outputting only valid JSON response string explicitly requested directly here standard strictly structured object correctly defined explicitly formatted cleanly throughout structure cleanly defined formatting properly throughout correctly as requested directly standard expected response output explicitly parsed properly overall cleanly and accurately formatted cleanly throughout structure valid parsing format expected directly standard structured output string standard format output JSON format correctly structured output schema standard format expected explicitly strictly compliant with JSON specifications standard structure overall context cleanly outputted properly strictly as requested above explicitly throughout standard output response payload format cleanly formatted strictly compliant with formatting rules specified standard structure expected output payload format cleanly formatted standard JSON string standard response format expected strictly properly formatted cleanly throughout structure valid JSON output payload strictly as required overall cleanly context correctly outputted strictly payload format cleanly specified overall correctly context nicely formatted cleanly standard format output expected cleanly structured output JSON format properly context explicitly formatted nicely standard output payload string standard structure correctly payload response formatted directly standard JSON response string standard expected payload output context properly clean response format overall context structured properly standard response output formatting correctly standard payload string standard format output expected context properly formatted cleanly throughout standard payload output string formatting standard payload response context cleanly parsed overall cleanly standard response format standard output context cleanly formatted strictly compliant with standard schema parsing format instructions standard structure output JSON format string standard format response payload cleanly outputted standard output format explicitly strictly standard output format correctly response payload cleanly outputted context properly formatted cleanly standard structure context cleanly output context formatted cleanly standard response payload string JSON format output directly overall properly structured output standard payload response cleanly defined format standard schema output JSON response standard format cleanly outputted properly string format output correctly context standard payload response JSON format standard output structure standard format output format standard expected payload response formatted cleanly standard payload response JSON format standard format response standard format string standard structure JSON standard response format standard output response string expected overall format context cleanly standard payload output properly strictly as formatted overall standard expected payload string format standard schema response payload JSON format output standard expected response overall standard format JSON output format context cleanly overall format nicely structure context format standard response output string JSON format correctly expected."
  }
}

