from rag.parser import CandidateMetadata, extract_text
from rag.ranker import JDMatchDetail
from app import clean_filename_to_name

def test_candidate_metadata_model():
    data = {
        "name": "Sarah Connor",
        "email": "sarah@resistance.org",
        "skills": ["Leadership", "Tactics", "Python"],
        "experience_years": 8.0,
        "resume_score": 95
    }
    model = CandidateMetadata(**data)
    assert model.name == "Sarah Connor"
    assert model.experience_years == 8.0
    assert "Leadership" in model.skills

def test_jd_match_model():
    data = {
        "match_percentage": 88.5,
        "ats_score": 84.0,
        "strengths": ["Strong Python background"],
        "gaps": ["Lacks AWS certification"],
        "recommendation": "Recommend",
        "explanation": "Solid candidate"
    }
    jd = JDMatchDetail(**data)
    assert jd.match_percentage == 88.5
    assert jd.recommendation == "Recommend"

def test_clean_filename_to_name():
    assert clean_filename_to_name("david_miller_resume.pdf") == "David Miller"
    assert clean_filename_to_name("cv_emily_clark_updated.docx") == "Emily Clark"

def test_extract_text_empty_file():
    assert extract_text("non_existent_file.pdf") == ""
    assert extract_text("unsupported.xyz") == ""
