# Data models and validation for CV Generator
from typing import List, Dict, Optional, Any
from dataclasses import dataclass, asdict


@dataclass
class PersonalInfo:
    """Personal information section"""
    name: str
    headline: str
    email: str
    phone: str
    linkedin: Optional[str] = None
    github: Optional[str] = None
    portfolio: Optional[str] = None


@dataclass
class ExperienceEntry:
    """Professional experience entry"""
    job_title: str
    company: str
    location: str
    start_date: str
    end_date: str
    achievements: List[str]


@dataclass
class ProjectEntry:
    """Project entry"""
    name: str
    tech_stack: List[str]
    start_date: str
    end_date: str
    description: List[str]
    github_link: Optional[str] = None
    demo_link: Optional[str] = None


@dataclass
class EducationEntry:
    """Education entry"""
    degree: str
    institution: str
    start_date: str
    end_date: str
    cgpa: Optional[str] = None


@dataclass
class CertificationEntry:
    """Certification entry"""
    name: str
    issuer: str
    year: str


@dataclass
class LeadershipEntry:
    """Leadership & Volunteering entry"""
    role: str
    organization: str
    start_date: str
    end_date: str
    contributions: List[str]


@dataclass
class AwardEntry:
    """Award & Achievement entry"""
    name: str
    year: str
    description: str


@dataclass
class CVData:
    """Complete CV data structure"""
    personal_info: PersonalInfo
    summary: Optional[str] = None
    skills: Optional[Dict[str, List[str]]] = None
    experience: Optional[List[ExperienceEntry]] = None
    projects: Optional[List[ProjectEntry]] = None
    education: Optional[List[EducationEntry]] = None
    certifications: Optional[List[CertificationEntry]] = None
    leadership: Optional[List[LeadershipEntry]] = None
    awards: Optional[List[AwardEntry]] = None

    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary for template rendering"""
        return {
            "personal_info": asdict(self.personal_info),
            "summary": self.summary,
            "skills": self.skills,
            "experience": [asdict(e) for e in (self.experience or [])],
            "projects": [asdict(p) for p in (self.projects or [])],
            "education": [asdict(e) for e in (self.education or [])],
            "certifications": [asdict(c) for c in (self.certifications or [])],
            "leadership": [asdict(l) for l in (self.leadership or [])],
            "awards": [asdict(a) for a in (self.awards or [])],
        }


def load_cv_from_json(data: Dict[str, Any]) -> CVData:
    """Load and validate CV data from JSON dictionary"""
    
    # Parse personal info (required)
    personal_info = PersonalInfo(
        name=data.get("personal_info", {}).get("name") or data.get("name"),
        headline=data.get("personal_info", {}).get("headline") or data.get("headline"),
        email=data.get("personal_info", {}).get("email") or data.get("email"),
        phone=data.get("personal_info", {}).get("phone") or data.get("phone"),
        linkedin=data.get("personal_info", {}).get("linkedin") or data.get("linkedin"),
        github=data.get("personal_info", {}).get("github") or data.get("github"),
        portfolio=data.get("personal_info", {}).get("portfolio") or data.get("portfolio"),
    )
    
    # Parse optional sections
    experience = []
    for exp in data.get("experience", []):
        experience.append(ExperienceEntry(
            job_title=exp.get("job_title"),
            company=exp.get("company"),
            location=exp.get("location", ""),
            start_date=exp.get("start_date"),
            end_date=exp.get("end_date"),
            achievements=exp.get("achievements", [])
        ))
    
    projects = []
    for proj in data.get("projects", []):
        projects.append(ProjectEntry(
            name=proj.get("name"),
            tech_stack=proj.get("tech_stack", []),
            start_date=proj.get("start_date"),
            end_date=proj.get("end_date"),
            description=proj.get("description", []),
            github_link=proj.get("github_link"),
            demo_link=proj.get("demo_link")
        ))
    
    education = []
    for edu in data.get("education", []):
        education.append(EducationEntry(
            degree=edu.get("degree"),
            institution=edu.get("institution"),
            start_date=edu.get("start_date"),
            end_date=edu.get("end_date"),
            cgpa=edu.get("cgpa")
        ))
    
    certifications = []
    for cert in data.get("certifications", []):
        certifications.append(CertificationEntry(
            name=cert.get("name"),
            issuer=cert.get("issuer"),
            year=cert.get("year")
        ))
    
    leadership = []
    for lead in data.get("leadership", []):
        leadership.append(LeadershipEntry(
            role=lead.get("role"),
            organization=lead.get("organization"),
            start_date=lead.get("start_date"),
            end_date=lead.get("end_date"),
            contributions=lead.get("contributions", [])
        ))
    
    awards = []
    for award in data.get("awards", []):
        awards.append(AwardEntry(
            name=award.get("name"),
            year=award.get("year"),
            description=award.get("description")
        ))
    
    return CVData(
        personal_info=personal_info,
        summary=data.get("summary"),
        skills=data.get("skills"),
        experience=experience if experience else None,
        projects=projects if projects else None,
        education=education if education else None,
        certifications=certifications if certifications else None,
        leadership=leadership if leadership else None,
        awards=awards if awards else None,
    )
