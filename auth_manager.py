"""
auth_manager.py - Authentication, User Registration & RBAC for Book Seva
Implements Google OAuth workflow simulation, permanent Book Seva IDs,
role-based permissions, and mission acceptance logging for all 15 Founding Devotees.
"""
import os
import json
from datetime import datetime
from typing import Dict, List, Optional, Any, Tuple

USERS_FILE = "users_db.json"

ROLE_PERMISSIONS = {
    "Founding Devotee": {
        "view_own_dashboard": True,
        "record_book_gifting": True,
        "sponsor_two_books": True,
        "view_own_chain": True,
        "view_all_chains": True,
        "manage_users": False,
        "generate_reports": "All",
        "description": "One of the 15 original devotees committed to sponsoring 1 book annually for 10 years."
    },
    "Chain Sponsor": {
        "view_own_dashboard": True,
        "record_book_gifting": True,
        "sponsor_two_books": True,
        "view_own_chain": True,
        "view_all_chains": False,
        "manage_users": False,
        "generate_reports": "Own",
        "description": "Voluntarily sponsors 2 new books after receiving a book or joining the initiative."
    },
    "Book Recipient": {
        "view_own_dashboard": True,
        "record_book_gifting": False,
        "sponsor_two_books": True,
        "view_own_chain": True,
        "view_all_chains": False,
        "manage_users": False,
        "generate_reports": "Own",
        "description": "Received a transcendental book as a free gift; encouraged to read and pass on wisdom."
    },
    "Seva Coordinator": {
        "view_own_dashboard": True,
        "record_book_gifting": True,
        "sponsor_two_books": True,
        "view_own_chain": True,
        "view_all_chains": True,
        "manage_users": True,
        "generate_reports": "Assigned scope",
        "description": "Coordinates book distributions, facilitates gentle follow-ups, and maintains registers."
    },
    "Administrator": {
        "view_own_dashboard": True,
        "record_book_gifting": True,
        "sponsor_two_books": True,
        "view_own_chain": True,
        "view_all_chains": True,
        "manage_users": True,
        "generate_reports": "All",
        "description": "System administrator managing permissions, audit logs, and mission configuration."
    }
}

# The 15 Founding Devotees of Book Seva
FOUNDING_DEVOTEES_DATA = [
    ("Sundar Gopal Das", "sundargopal@iskcon.org", "Visakhapatnam, AP", "Hare Krishna Movement Vizag / ISKCON Gambheeram"),
    ("Bhakta Mayank", "mayank.bhakta@gmail.com", "Mumbai, MH", "ISKCON Juhu"),
    ("Radhika Devi Dasi", "radhika.dasi@gmail.com", "Bengaluru, KA", "ISKCON Bangalore"),
    ("Govinda Priya Das", "govinda.priya@gmail.com", "Kolkata, WB", "ISKCON Mayapur / Kolkata"),
    ("Krishna Sevak Das", "krishna.sevak@gmail.com", "Hyderabad, TS", "ISKCON Abids"),
    ("Ananda Murari Das", "ananda.murari@gmail.com", "Delhi / NCR", "ISKCON East of Kailash"),
    ("Vrindavan Chandra Das", "vrindavan.chandra@gmail.com", "Vrindavan, UP", "ISKCON Krishna Balaram Mandir"),
    ("Chaitanya Charan Das", "chaitanya.charan@gmail.com", "Pune, MH", "ISKCON NVCC Pune"),
    ("Madhav Charan Das", "madhav.charan@gmail.com", "Chennai, TN", "ISKCON Chennai"),
    ("Damodar Priya Das", "damodar.priya@gmail.com", "Ahmedabad, GJ", "ISKCON Ahmedabad"),
    ("Rupanuga Das", "rupanuga.das@gmail.com", "Jaipur, RJ", "ISKCON Jaipur"),
    ("Balaram Sevak Das", "balaram.sevak@gmail.com", "Surat, GJ", "ISKCON Surat"),
    ("Gauranga Prema Dasi", "gauranga.prema@gmail.com", "Coimbatore, TN", "ISKCON Coimbatore"),
    ("Jagannath Kripa Das", "jagannath.kripa@gmail.com", "Bhubaneswar, OD", "ISKCON Bhubaneswar"),
    ("Nimai Sundar Das", "nimai.sundar@gmail.com", "Visakhapatnam, AP", "ISKCON Gambheeram Vizag")
]

DEFAULT_USERS: List[Dict[str, Any]] = []

for idx, (name, email, city, temple) in enumerate(FOUNDING_DEVOTEES_DATA, start=1):
    DEFAULT_USERS.append({
        "book_seva_id": f"BS-U-{idx:06d}",
        "name": name,
        "email": email,
        "mobile": f"+91 98765 {idx:05d}",
        "city": city,
        "temple": temple,
        "role": "Founding Devotee",
        "is_founding_devotee": True,
        "founding_devotee_number": idx,
        "registered_at": f"2026-01-{idx:02d}T10:00:00",
        "mission_accepted": True,
        "mission_version": "v1.0-2026",
        "acceptance_timestamp": f"2026-01-{idx:02d}T10:05:00",
        "status": "Active"
    })

# Chain Sponsor & Admin
DEFAULT_USERS.append({
    "book_seva_id": "BS-U-000016",
    "name": "Rajesh Sharma",
    "email": "rajesh.sharma@example.com",
    "mobile": "+91 98765 43210",
    "city": "Visakhapatnam, AP",
    "temple": "General Congregation",
    "role": "Chain Sponsor",
    "is_founding_devotee": False,
    "founding_devotee_number": None,
    "registered_at": "2026-01-16T12:00:00",
    "mission_accepted": True,
    "mission_version": "v1.0-2026",
    "acceptance_timestamp": "2026-01-16T12:05:00",
    "status": "Active"
})

DEFAULT_USERS.append({
    "book_seva_id": "BS-U-000020",
    "name": "Seva Coordinator (Admin)",
    "email": "coordinator@bookseva.org",
    "mobile": "+91 94400 12345",
    "city": "Visakhapatnam, AP",
    "temple": "ISKCON Gambheeram Vizag",
    "role": "Administrator",
    "is_founding_devotee": False,
    "founding_devotee_number": None,
    "registered_at": "2026-01-01T08:00:00",
    "mission_accepted": True,
    "mission_version": "v1.0-2026",
    "acceptance_timestamp": "2026-01-01T08:05:00",
    "status": "Active"
})


class AuthManager:
    def __init__(self, filepath: str = USERS_FILE):
        self.filepath = filepath
        self._ensure_file()

    def _ensure_file(self):
        if not os.path.exists(self.filepath):
            self.save_all(DEFAULT_USERS)

    def load_all(self) -> List[Dict[str, Any]]:
        try:
            with open(self.filepath, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            return DEFAULT_USERS

    def save_all(self, users: List[Dict[str, Any]]):
        with open(self.filepath, "w", encoding="utf-8") as f:
            json.dump(users, f, indent=2, ensure_ascii=False)

    def get_user_by_email(self, email: str) -> Optional[Dict[str, Any]]:
        users = self.load_all()
        for u in users:
            if u["email"].lower() == email.strip().lower():
                return u
        return None

    def get_user_by_id(self, book_seva_id: str) -> Optional[Dict[str, Any]]:
        users = self.load_all()
        for u in users:
            if u["book_seva_id"] == book_seva_id:
                return u
        return None

    def generate_next_user_id(self) -> str:
        users = self.load_all()
        max_num = 0
        for u in users:
            bid = u.get("book_seva_id", "")
            if bid.startswith("BS-U-"):
                try:
                    num = int(bid.replace("BS-U-", ""))
                    if num > max_num:
                        max_num = num
                except ValueError:
                    pass
        next_num = max_num + 1
        return f"BS-U-{next_num:06d}"

    def register_user(
        self,
        name: str,
        email: str,
        mobile: str,
        city: str,
        temple: str,
        role: str,
        mission_accepted: bool
    ) -> Tuple[bool, str, Optional[Dict[str, Any]]]:
        if not mission_accepted:
            return False, "You must accept the sacred mission and voluntary principles to proceed.", None

        existing = self.get_user_by_email(email)
        if existing:
            return False, f"A user with email {email} is already registered with ID {existing['book_seva_id']}.", existing

        new_id = self.generate_next_user_id()
        now_str = datetime.now().isoformat()

        users = self.load_all()
        founding_count = len([u for u in users if u.get("is_founding_devotee")])
        is_fd = (role == "Founding Devotee")
        fd_num = founding_count + 1 if is_fd else None

        user_record = {
            "book_seva_id": new_id,
            "name": name.strip(),
            "email": email.strip().lower(),
            "mobile": mobile.strip(),
            "city": city.strip(),
            "temple": temple.strip() or "General Congregation",
            "role": role,
            "is_founding_devotee": is_fd,
            "founding_devotee_number": fd_num,
            "registered_at": now_str,
            "mission_accepted": True,
            "mission_version": "v1.0-2026",
            "acceptance_timestamp": now_str,
            "status": "Active"
        }

        users.append(user_record)
        self.save_all(users)
        return True, f"Welcome to Book Seva! Your permanent ID is {new_id}.", user_record

    def get_role_permissions(self, role: str) -> Dict[str, Any]:
        return ROLE_PERMISSIONS.get(role, ROLE_PERMISSIONS["Book Recipient"])
