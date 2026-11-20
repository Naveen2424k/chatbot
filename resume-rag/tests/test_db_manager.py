import os
import gc
import tempfile
import pytest
from database.db_manager import DBManager

@pytest.fixture
def temp_db():
    temp_file = tempfile.NamedTemporaryFile(suffix=".db", delete=False)
    temp_path = temp_file.name
    temp_file.close()
    
    db = DBManager(db_path=temp_path)
    yield db
    
    del db
    gc.collect()
    if os.path.exists(temp_path):
        try:
            os.remove(temp_path)
        except Exception:
            pass

def test_add_and_get_candidate(temp_db):
    cand_data = {
        "id": "alex_resume.pdf",
        "name": "Alex Mercer",
        "email": "alex@example.com",
        "skills": "Python, React, FastApi",
        "experience_years": 4.5,
        "experience_details": "4 years building distributed systems",
        "education": "B.S. in Computer Science",
        "resume_score": 88,
        "summary": "Full stack engineer with cloud experience",
        "resume_path": "/path/to/alex_resume.pdf"
    }
    
    assert temp_db.add_or_update_candidate(cand_data) is True
    
    cand = temp_db.get_candidate("alex_resume.pdf")
    assert cand is not None
    assert cand["name"] == "Alex Mercer"
    assert cand["email"] == "alex@example.com"
    assert cand["experience_years"] == 4.5
    assert cand["resume_score"] == 88

def test_update_jd_match(temp_db):
    cand_data = {
        "id": "cand_jd.pdf",
        "name": "Jordan Smith",
        "resume_score": 80
    }
    temp_db.add_or_update_candidate(cand_data)
    
    success = temp_db.update_jd_match(
        candidate_id="cand_jd.pdf",
        ats_score=85.0,
        match_percentage=90.5,
        jd_analysis='{"recommendation": "Strongly Recommend", "strengths": ["Python"]}'
    )
    assert success is True
    
    cand = temp_db.get_candidate("cand_jd.pdf")
    assert cand["ats_score"] == 85.0
    assert cand["match_percentage"] == 90.5
    assert "Strongly Recommend" in cand["jd_analysis"]

def test_shortlist_functionality(temp_db):
    cand_data = {"id": "shortlist_cand.pdf", "name": "Sam"}
    temp_db.add_or_update_candidate(cand_data)
    
    assert temp_db.is_shortlisted("shortlist_cand.pdf") is False
    
    # Toggle to shortlisted
    status = temp_db.toggle_shortlist("shortlist_cand.pdf", "Top tier backend candidate")
    assert status is True
    assert temp_db.is_shortlisted("shortlist_cand.pdf") is True
    assert "shortlist_cand.pdf" in temp_db.get_shortlisted_ids()
    
    # Toggle back
    status2 = temp_db.toggle_shortlist("shortlist_cand.pdf")
    assert status2 is False
    assert temp_db.is_shortlisted("shortlist_cand.pdf") is False

def test_upload_logs(temp_db):
    temp_db.log_upload("test_resume.pdf", "Success", "Extracted 5 skills")
    temp_db.log_upload("corrupt.pdf", "Failed", "No text extracted")
    
    logs = temp_db.get_upload_logs()
    assert len(logs) == 2
    assert logs[0]["filename"] == "corrupt.pdf"
    assert logs[0]["status"] == "Failed"
    assert logs[1]["filename"] == "test_resume.pdf"
    assert logs[1]["status"] == "Success"

def test_duplicate_detection(temp_db):
    cand = {"id": "resume_dup.pdf", "name": "Duplicate Person", "email": "dup@example.com"}
    temp_db.add_or_update_candidate(cand)
    
    # Duplicate by filename
    assert temp_db.candidate_exists("resume_dup.pdf") is not None
    # Duplicate by email
    assert temp_db.candidate_exists("other_file.pdf", "dup@example.com") is not None
    # Non duplicate
    assert temp_db.candidate_exists("new_person.pdf", "new@example.com") is None
