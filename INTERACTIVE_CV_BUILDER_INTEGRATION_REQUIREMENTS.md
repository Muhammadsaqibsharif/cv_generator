# INTERACTIVE_CV_BUILDER_INTEGRATION_REQUIREMENTS.md

# Project Goal

Convert the existing JSON-based CV Generator into a complete interactive web application.

The current PDF generation system already works and must remain the source of truth.

The new UI must collect user data, build the JSON structure, and pass it to the existing generator.

The PDF generation architecture must not be replaced.

---

# Existing Project Structure

```text
cv-generator/
│
├── app.py
├── requirements.txt
│
├── templates/
│   ├── professional.html
│   ├── modern.html
│   └── minimal.html
│
├── static/
│   ├── css/
│   │   ├── professional.css
│   │   ├── modern.css
│   │   └── minimal.css
│
├── data/
│   ├── sample.json
│
├── output/
│   └── generated_cv.pdf
│
└── generator/
    ├── pdf_generator.py
    ├── html_renderer.py
    └── models.py
```

---

# Critical Rule

DO NOT:

* Rename existing files.
* Move existing files.
* Delete existing files.
* Replace generator logic.
* Replace HTML templates.
* Replace CSS themes.

The current flow must remain:

JSON
↓
html_renderer.py
↓
professional.html / modern.html / minimal.html
↓
pdf_generator.py
↓
generated_cv.pdf

The UI must simply create the JSON.

---

# New Modules To Create

Add only the following:

```text
cv-generator/
│
├── routes/
│   ├── web_routes.py
│   ├── api_routes.py
│
├── services/
│   ├── resume_service.py
│   ├── json_service.py
│
├── forms/
│   ├── validators.py
│
├── templates/
│   ├── dashboard.html
│   ├── resume_wizard.html
│   ├── preview.html
│   └── success.html
│
├── static/
│   ├── js/
│   │   ├── wizard.js
│   │   ├── preview.js
│   │   └── validation.js
│   │
│   └── css/
│       └── app.css
```

No duplicate templates folder.

No duplicate static folder.

Reuse existing folders.

---

# Application Startup

Running:

```bash
python app.py
```

must:

1. Start Flask.
2. Register all routes.
3. Open the web application.
4. Allow resume creation.
5. Generate PDFs.

No additional commands required.

---

# Landing Page

URL:

```text
/
```

Title:

Professional ATS Resume Builder

Buttons:

Create Resume

Import Resume JSON

Load Draft

Themes Preview

---

# Resume Creation Wizard

Do not use a single long page.

Use a professional multi-step wizard.

Steps:

1. Personal Information
2. Summary
3. Skills
4. Experience
5. Projects
6. Education
7. Certifications
8. Leadership
9. Awards
10. Preview & Generate

Progress bar required.

Back button required.

Next button required.

---

# Optional Sections

All sections except Personal Information are optional.

User selects sections using:

☑ Summary

☑ Skills

☑ Experience

☐ Certifications

☐ Awards

Only selected sections:

* appear in forms
* appear in JSON
* appear in PDF

Never render empty sections.

---

# Personal Information Form

Fields:

Full Name *

Professional Title *

Email *

Phone *

LinkedIn

GitHub

Portfolio

Location

Validation:

Email validation

URL validation

Required field validation

Real-time validation feedback

---

# Summary Section

Textarea

Maximum:

500 characters

Show character counter.

Provide placeholder guidance.

---

# Skills Section

Allow dynamic categories.

Example:

Languages
Python, Dart, Java

Frameworks
Flutter, FastAPI

Database
Firebase, PostgreSQL

Users can:

Add Category

Remove Category

Edit Category

Unlimited categories allowed.

---

# Experience Section

Dynamic entries.

Fields:

Job Title *

Company *

Location

Start Date *

End Date

Present Checkbox

Achievements

User can:

Add Experience

Delete Experience

Reorder Experience

Add Achievement Bullets

Unlimited entries allowed.

---

# Projects Section

Fields:

Project Name *

Tech Stack

Description

GitHub URL

Live Demo URL

Start Date

End Date

Achievements

Users can add unlimited projects.

Support drag-and-drop reordering.

---

# Education Section

Fields:

Degree

Institution

CGPA

Start Year

End Year

Unlimited entries.

---

# Certifications Section

Fields:

Certification Name

Issuer

Issue Date

Credential URL

Optional.

---

# Leadership Section

Fields:

Role

Organization

Dates

Achievements

Optional.

---

# Awards Section

Fields:

Award Name

Year

Description

Optional.

---

# Theme Selection

Allow users to choose:

Professional

Modern

Minimal

These themes already exist.

Connect selection directly to:

professional.html

modern.html

minimal.html

and corresponding CSS files.

Do not create duplicate themes.

---

# Live Preview

Create a real-time preview panel.

As user edits:

Preview updates automatically.

No page refresh.

Preview should closely match final PDF output.

---

# Save Draft

Allow saving form data into:

```text
data/drafts/
```

Format:

```json
resume_draft.json
```

User can continue later.

---

# Import JSON

Allow uploading:

```json
resume.json
```

Automatically populate all form fields.

---

# Export JSON

Allow downloading current resume data.

Output:

```json
resume.json
```

---

# Generate PDF Workflow

User clicks:

Generate PDF

System:

1. Validate data.
2. Build JSON.
3. Save temporary JSON.
4. Pass JSON to existing generator.
5. Generate HTML.
6. Generate PDF.
7. Save PDF in output/.
8. Return download link.

Reuse existing:

generator/html_renderer.py

generator/pdf_generator.py

Do not rewrite them.

---

# Validation Rules

Required:

Full Name

Professional Title

Email

At least one of:

Experience

OR

Projects

Prevent invalid dates.

Prevent invalid URLs.

Prevent invalid email addresses.

---

# UI Design Requirements

Use:

Bootstrap 5

HTML5

CSS3

Vanilla JavaScript

No React.

No Vue.

No Angular.

Keep deployment simple.

---

# Code Quality

Use modular architecture.

Routes contain routing only.

Services contain business logic.

Templates contain presentation only.

Avoid duplicated code.

Follow Flask best practices.

---

# Future Compatibility

Architecture must allow future addition of:

* AI Resume Writer
* AI Summary Generator
* AI Bullet Generator
* ATS Scoring
* Resume Review
* Multiple Languages
* Multiple Resume Versions

without changing the existing generator architecture.

---

# Final Success Criteria

A user should be able to:

1. Open localhost.
2. Fill professional resume data.
3. Choose desired sections.
4. Select theme.
5. Preview resume.
6. Generate ATS-friendly PDF.
7. Download PDF.

All while keeping the existing generator and theme system intact.
