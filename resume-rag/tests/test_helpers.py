from utils.helpers import (
    sanitize_filename,
    extract_name_from_filename,
    parse_jd_analysis_data,
    get_unique_skills,
    calculate_score_grade,
    export_candidates_csv
)

def test_sanitize_filename():
    unsafe = "../../../etc/passwd/resume.pdf"
    assert ".." not in sanitize_filename(unsafe)
    assert sanitize_filename("my resume (1).pdf") == "my resume _1_.pdf"

def test_extract_name_from_filename():
    assert extract_name_from_filename("john_doe_resume_2024.pdf") == "John Doe"
    assert extract_name_from_filename("alice-smith-cv-final.docx") == "Alice Smith"

def test_parse_jd_analysis_data():
    raw_dict = {"recommendation": "Recommend", "ats_score": 85}
    assert parse_jd_analysis_data(raw_dict)["recommendation"] == "Recommend"
    
    raw_str = '{"recommendation": "Strongly Recommend", "ats_score": 92}'
    assert parse_jd_analysis_data(raw_str)["recommendation"] == "Strongly Recommend"
    
    empty = parse_jd_analysis_data("")
    assert empty["recommendation"] == "N/A"

def test_get_unique_skills():
    candidates = [
        {"skills": "Python, React, Docker"},
        {"skills": "Python, fastAPI, docker"},
        {"skills": "React, TypeScript"}
    ]
    skills = get_unique_skills(candidates)
    skills_dict = dict(skills)
    assert skills_dict["Python"] == 2
    assert skills_dict["Docker"] == 2
    assert skills_dict["React"] == 2
    assert skills_dict["Typescript"] == 1

def test_calculate_score_grade():
    grade, color = calculate_score_grade(90)
    assert "A+" in grade
    
    grade_b, _ = calculate_score_grade(65)
    assert "B" in grade_b

def test_export_candidates_csv():
    candidates = [
        {"id": "c1.pdf", "name": "Jane", "email": "jane@example.com", "resume_score": 85}
    ]
    csv_bytes = export_candidates_csv(candidates, ["c1.pdf"])
    csv_text = csv_bytes.decode('utf-8')
    assert "Jane" in csv_text
    assert "jane@example.com" in csv_text
    assert "shortlisted" in csv_text
    assert "Yes" in csv_text
