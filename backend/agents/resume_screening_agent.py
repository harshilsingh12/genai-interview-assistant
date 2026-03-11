"""
Resume Screening Agent
This module handles the AI-powered resume screening pipeline:
1. Extract text from PDF
2. Clean text
3. Extract skills using Groq LLM
4. Compare skills and calculate match percentage
5. Generate screening report
"""

import re
import PyPDF2
import json
from typing import Tuple, List, Dict
from groq import Groq
from config import GROQ_API_KEY, GROQ_MODEL


class ResumeScreeningAgent:
    """AI Agent for screening resumes against job descriptions"""

    def __init__(self):
        """Initialize the screening agent with Groq LLM client"""
        self.client = Groq(api_key=GROQ_API_KEY)
        self.model = GROQ_MODEL

    def extract_text_from_pdf(self, file_path: str) -> str:
        """
        Extract text from PDF file
        
        Args:
            file_path: Path to PDF file
            
        Returns:
            Extracted text from PDF
        """
        try:
            text = ""
            with open(file_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                # Extract text from all pages
                for page in pdf_reader.pages:
                    text += page.extract_text()
            return text
        except Exception as e:
            raise Exception(f"Error extracting PDF: {str(e)}")

    def clean_text(self, text: str) -> str:
        """
        Clean and normalize text
        
        Args:
            text: Raw text to clean
            
        Returns:
            Cleaned text
        """
        # Convert to lowercase
        text = text.lower()
        
        # Remove extra whitespace
        text = re.sub(r'\s+', ' ', text)
        
        # Remove special characters but keep alphanumeric and basic punctuation
        text = re.sub(r'[^\w\s\.\,\-\+\#]', '', text)
        
        return text.strip()

    def extract_skills(self, text: str) -> List[str]:
        """
        Extract skills from text using Groq LLM
        
        Args:
            text: Text to extract skills from
            
        Returns:
            List of extracted skills
        """
        prompt = f"""Extract all technical skills, programming languages, frameworks, tools, and technologies from the following text. 
Return ONLY a JSON array of skills (lowercase, no duplicates). Example: ["python", "react", "aws", "docker"]

Text:
{text}

Return only the JSON array, nothing else."""
        
        try:
            message = self.client.chat.completions.create(
                model=self.model,
                messages=[{"role": "user", "content": prompt}],
                temperature=0.3,
                max_tokens=500
            )
            
            response_text = message.choices[0].message.content.strip()
            
            # Parse JSON response
            skills = json.loads(response_text)
            return [skill.lower().strip() for skill in skills if skill]
        except json.JSONDecodeError:
            # Fallback if JSON parsing fails
            return []
        except Exception as e:
            print(f"Error extracting skills with LLM: {str(e)}")
            return []

    def calculate_skill_match_percentage(self, resume_skills: List[str], required_skills: List[str]) -> float:
        """
        Calculate skill match percentage based on matched skills
        
        Args:
            resume_skills: Skills extracted from resume
            required_skills: Required skills from job description
            
        Returns:
            Match percentage (0-100)
        """
        if not required_skills:
            return 100.0
        
        resume_skills_set = set(skill.lower().strip() for skill in resume_skills)
        required_skills_set = set(skill.lower().strip() for skill in required_skills)
        
        # Count matched skills
        matched = len(resume_skills_set.intersection(required_skills_set))
        
        # Calculate percentage
        percentage = (matched / len(required_skills_set)) * 100
        return float(percentage)

    def compare_skills(self, resume_skills: List[str], required_skills: List[str]) -> Tuple[List[str], List[str]]:
        """
        Compare resume skills with job description required skills
        
        Args:
            resume_skills: Skills extracted from resume
            required_skills: Required skills from job description
            
        Returns:
            Tuple of (matched_skills, missing_skills)
        """
        resume_skills_set = set(skill.lower().strip() for skill in resume_skills)
        required_skills_set = set(skill.lower().strip() for skill in required_skills)
        
        # Find matched skills
        matched_skills = list(resume_skills_set.intersection(required_skills_set))
        
        # Find missing skills
        missing_skills = list(required_skills_set - resume_skills_set)
        
        return matched_skills, missing_skills

    def generate_report(
        self,
        match_percentage: float,
        matched_skills: List[str],
        missing_skills: List[str]
    ) -> str:
        """
        Generate a structured screening report
        
        Args:
            match_percentage: Skill match percentage
            matched_skills: List of matched skills
            missing_skills: List of missing skills
            
        Returns:
            Formatted report string
        """
        report = f"""
RESUME SCREENING REPORT
=======================

Skill Match Score: {match_percentage:.1f}%

Matched Skills ({len(matched_skills)}):
"""
        if matched_skills:
            for skill in sorted(matched_skills):
                report += f"  - {skill.title()}\n"
        else:
            report += "  None\n"
        
        report += f"\nMissing Skills ({len(missing_skills)}):\n"
        if missing_skills:
            for skill in sorted(missing_skills):
                report += f"  - {skill.title()}\n"
        else:
            report += "  None\n"
        
        # Add recommendation based on score
        report += "\nRecommendation:\n"
        if match_percentage >= 70:
            report += "  [PASS] Candidate meets requirements and can proceed to interview stage.\n"
        else:
            report += "  [FAIL] Candidate does not meet minimum requirements. Consider for future opportunities.\n"
        
        return report

    def screen_resume(
        self,
        resume_text: str,
        jd_text: str,
        jd_required_skills: List[str]
    ) -> Dict:
        """
        Complete screening pipeline: extract skills using LLM, compare, and report
        
        Args:
            resume_text: Extracted resume text
            jd_text: Job description text
            jd_required_skills: Required skills from JD
            
        Returns:
            Dictionary with screening results
        """
        # Step 1: Clean texts
        resume_cleaned = self.clean_text(resume_text)
        
        # Step 2: Extract skills from resume using LLM
        resume_skills = self.extract_skills(resume_cleaned)
        
        # Step 3: Calculate skill match percentage
        match_percentage = self.calculate_skill_match_percentage(resume_skills, jd_required_skills)
        
        # Step 4: Compare skills
        matched_skills, missing_skills = self.compare_skills(resume_skills, jd_required_skills)
        
        # Step 5: Generate report
        report = self.generate_report(match_percentage, matched_skills, missing_skills)
        
        # Step 6: Determine status
        status = "Eligible for Interview" if match_percentage >= 70 else "Rejected"
        
        return {
            "similarity_score": match_percentage,
            "matched_skills": matched_skills,
            "missing_skills": missing_skills,
            "report": report,
            "status": status
        }
