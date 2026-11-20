import os
import sqlite3
import logging
from datetime import datetime
from typing import List, Dict, Any, Optional

# Setup logger
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger("DBManager")

class DBManager:
    """Manages the SQLite database for candidate metadata, ATS scoring, shortlisting, and upload logs."""
    
    def __init__(self, db_path: str = None):
        if db_path is None:
            # Place database/metadata.db in the directory of this file
            current_dir = os.path.dirname(os.path.abspath(__file__))
            self.db_path = os.path.join(current_dir, "metadata.db")
        else:
            self.db_path = db_path
            
        os.makedirs(os.path.dirname(self.db_path), exist_ok=True)
        self.init_db()

    def get_connection(self):
        """Returns a connection to the SQLite database."""
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row  # Enables access by column name
        return conn

    def init_db(self):
        """Initializes the database schema if it doesn't exist."""
        conn = self.get_connection()
        try:
            with conn:
                cursor = conn.cursor()
                cursor.execute("""
                    CREATE TABLE IF NOT EXISTS candidates (
                        id TEXT PRIMARY KEY,
                        name TEXT,
                        email TEXT,
                        skills TEXT,
                        experience_years REAL,
                        experience_details TEXT,
                        education TEXT,
                        resume_score INTEGER,
                        summary TEXT,
                        resume_path TEXT,
                        ats_score REAL,
                        match_percentage REAL,
                        jd_analysis TEXT
                    )
                """)
                cursor.execute("""
                    CREATE TABLE IF NOT EXISTS candidate_shortlist (
                        candidate_id TEXT PRIMARY KEY,
                        shortlisted_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                        notes TEXT DEFAULT '',
                        FOREIGN KEY (candidate_id) REFERENCES candidates(id) ON DELETE CASCADE
                    )
                """)
                cursor.execute("""
                    CREATE TABLE IF NOT EXISTS upload_logs (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        filename TEXT,
                        status TEXT,
                        message TEXT,
                        timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                    )
                """)
                logger.info("Database initialized successfully with all tables.")
        except Exception as e:
            logger.error(f"Error initializing database: {e}")
            raise e
        finally:
            conn.close()

    def add_or_update_candidate(self, candidate_data: Dict[str, Any]) -> bool:
        """
        Inserts a new candidate or updates an existing one if the ID already exists.
        
        Args:
            candidate_data: Dictionary containing candidate fields.
        """
        sql = """
            INSERT INTO candidates (
                id, name, email, skills, experience_years, 
                experience_details, education, resume_score, 
                summary, resume_path
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ON CONFLICT(id) DO UPDATE SET
                name=excluded.name,
                email=excluded.email,
                skills=excluded.skills,
                experience_years=excluded.experience_years,
                experience_details=excluded.experience_details,
                education=excluded.education,
                resume_score=excluded.resume_score,
                summary=excluded.summary,
                resume_path=excluded.resume_path
        """
        conn = self.get_connection()
        try:
            with conn:
                cursor = conn.cursor()
                cursor.execute(sql, (
                    candidate_data['id'],
                    candidate_data.get('name', 'Unknown'),
                    candidate_data.get('email', ''),
                    candidate_data.get('skills', ''),
                    float(candidate_data.get('experience_years', 0.0) or 0.0),
                    candidate_data.get('experience_details', ''),
                    candidate_data.get('education', ''),
                    int(candidate_data.get('resume_score', 0) or 0),
                    candidate_data.get('summary', ''),
                    candidate_data.get('resume_path', '')
                ))
                logger.info(f"Candidate {candidate_data.get('name')} saved successfully.")
                return True
        except Exception as e:
            logger.error(f"Error saving candidate {candidate_data.get('id')}: {e}")
            return False
        finally:
            conn.close()

    def update_jd_match(self, candidate_id: str, ats_score: float, match_percentage: float, jd_analysis: str) -> bool:
        """Updates the JD match scores and details for a candidate."""
        sql = """
            UPDATE candidates 
            SET ats_score = ?, match_percentage = ?, jd_analysis = ?
            WHERE id = ?
        """
        conn = self.get_connection()
        try:
            with conn:
                cursor = conn.cursor()
                cursor.execute(sql, (ats_score, match_percentage, jd_analysis, candidate_id))
                logger.info(f"JD Match updated for candidate {candidate_id}.")
                return True
        except Exception as e:
            logger.error(f"Error updating JD match for candidate {candidate_id}: {e}")
            return False
        finally:
            conn.close()

    def get_all_candidates(self) -> List[Dict[str, Any]]:
        """Retrieves all candidates from the database."""
        conn = self.get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM candidates")
            rows = cursor.fetchall()
            return [dict(row) for row in rows]
        except Exception as e:
            logger.error(f"Error retrieving candidates: {e}")
            return []
        finally:
            conn.close()

    def get_candidate(self, candidate_id: str) -> Optional[Dict[str, Any]]:
        """Retrieves a single candidate by ID."""
        conn = self.get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM candidates WHERE id = ?", (candidate_id,))
            row = cursor.fetchone()
            return dict(row) if row else None
        except Exception as e:
            logger.error(f"Error retrieving candidate {candidate_id}: {e}")
            return None
        finally:
            conn.close()

    def delete_candidate(self, candidate_id: str) -> bool:
        """Deletes a candidate by ID."""
        conn = self.get_connection()
        try:
            with conn:
                cursor = conn.cursor()
                cursor.execute("DELETE FROM candidates WHERE id = ?", (candidate_id,))
                cursor.execute("DELETE FROM candidate_shortlist WHERE candidate_id = ?", (candidate_id,))
                logger.info(f"Candidate {candidate_id} deleted from database.")
                return True
        except Exception as e:
            logger.error(f"Error deleting candidate {candidate_id}: {e}")
            return False
        finally:
            conn.close()

    def clear_database(self) -> bool:
        """Deletes all candidate records."""
        conn = self.get_connection()
        try:
            with conn:
                cursor = conn.cursor()
                cursor.execute("DELETE FROM candidates")
                cursor.execute("DELETE FROM candidate_shortlist")
                cursor.execute("DELETE FROM upload_logs")
                logger.info("All records cleared from database.")
                return True
        except Exception as e:
            logger.error(f"Error clearing database: {e}")
            return False
        finally:
            conn.close()

    def clear_jd_results(self) -> bool:
        """Resets all JD match scores to NULL."""
        conn = self.get_connection()
        try:
            with conn:
                cursor = conn.cursor()
                cursor.execute("""
                    UPDATE candidates 
                    SET ats_score = NULL, match_percentage = NULL, jd_analysis = NULL
                """)
                logger.info("JD match scores cleared for all candidates.")
                return True
        except Exception as e:
            logger.error(f"Error clearing JD match scores: {e}")
            return False
        finally:
            conn.close()

    # ----------------- BACKWARD-COMPATIBLE EXTENSIONS -----------------

    def toggle_shortlist(self, candidate_id: str, notes: str = "") -> bool:
        """Toggles a candidate's shortlist status."""
        conn = self.get_connection()
        try:
            with conn:
                cursor = conn.cursor()
                cursor.execute("SELECT 1 FROM candidate_shortlist WHERE candidate_id = ?", (candidate_id,))
                exists = cursor.fetchone()
                if exists:
                    cursor.execute("DELETE FROM candidate_shortlist WHERE candidate_id = ?", (candidate_id,))
                else:
                    cursor.execute(
                        "INSERT INTO candidate_shortlist (candidate_id, notes) VALUES (?, ?)",
                        (candidate_id, notes)
                    )
                return not bool(exists)
        except Exception as e:
            logger.error(f"Error toggling shortlist for {candidate_id}: {e}")
            return False
        finally:
            conn.close()

    def is_shortlisted(self, candidate_id: str) -> bool:
        """Checks if a candidate is in the shortlist."""
        conn = self.get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute("SELECT 1 FROM candidate_shortlist WHERE candidate_id = ?", (candidate_id,))
            return cursor.fetchone() is not None
        except Exception as e:
            logger.error(f"Error checking shortlist status: {e}")
            return False
        finally:
            conn.close()

    def get_shortlisted_ids(self) -> List[str]:
        """Returns all shortlisted candidate IDs."""
        conn = self.get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute("SELECT candidate_id FROM candidate_shortlist")
            return [row[0] for row in cursor.fetchall()]
        except Exception as e:
            logger.error(f"Error getting shortlisted candidates: {e}")
            return []
        finally:
            conn.close()

    def log_upload(self, filename: str, status: str, message: str = "") -> bool:
        """Logs resume upload activity."""
        conn = self.get_connection()
        try:
            with conn:
                cursor = conn.cursor()
                cursor.execute(
                    "INSERT INTO upload_logs (filename, status, message) VALUES (?, ?, ?)",
                    (filename, status, message)
                )
                return True
        except Exception as e:
            logger.error(f"Error logging upload: {e}")
            return False
        finally:
            conn.close()

    def get_upload_logs(self, limit: int = 50) -> List[Dict[str, Any]]:
        """Returns recent upload logs ordered by latest first."""
        conn = self.get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM upload_logs ORDER BY id DESC, timestamp DESC LIMIT ?", (limit,))
            rows = cursor.fetchall()
            return [dict(row) for row in rows]
        except Exception as e:
            logger.error(f"Error retrieving upload logs: {e}")
            return []
        finally:
            conn.close()

    def candidate_exists(self, filename: str, email: str = "") -> Optional[str]:
        """Checks if a candidate already exists by ID (filename) or email."""
        conn = self.get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute("SELECT id, name FROM candidates WHERE id = ?", (filename,))
            row = cursor.fetchone()
            if row:
                return f"Filename match: Candidate '{row['name']}' already registered."
            if email and email.strip():
                cursor.execute("SELECT id, name FROM candidates WHERE email = ?", (email.strip(),))
                row_email = cursor.fetchone()
                if row_email:
                    return f"Email match: Candidate '{row_email['name']}' ({email}) already registered."
            return None
        except Exception as e:
            logger.error(f"Error checking duplicate: {e}")
            return None
        finally:
            conn.close()
