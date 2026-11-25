"""
data_manager.py - Manages the Book Distribution Register and Chain Network
Handles persistence, tree structure mapping, 2-book chain creation, and query insights.
"""
import os
import json
from typing import List, Dict, Any, Optional
import pandas as pd
from datetime import datetime

DEFAULT_DATA_FILE = "book_distribution_register.json"

SAMPLE_RECORDS: List[Dict[str, Any]] = [
    {
        "chain_id": "BK-0001",
        "parent_chain_id": None,
        "generation": 1,
        "year": 2026,
        "commitment_year": 1,
        "book": "Śrīmad-Bhāgavatam (Set / Canto 1)",
        "donor": "Sundar Gopal Das (Founding Devotee 001)",
        "donor_location": "Visakhapatnam, AP",
        "recipient": "Rajesh Sharma",
        "recipient_location": "Visakhapatnam, AP",
        "recipient_contact": "+91 98765 43210",
        "date_gifted": "2026-01-15",
        "status": "Completed (Sponsored 2 New Books)",
        "next_recipients": ["Dr. Amit Verma", "Pooja Sharma"],
        "notes": "Rajesh read Canto 1 with deep reverence. Voluntarily stepped forward to sponsor two Bhagavad-gītās for his circle."
    },
    {
        "chain_id": "BK-0001-A",
        "parent_chain_id": "BK-0001",
        "generation": 2,
        "year": 2026,
        "commitment_year": None,
        "book": "Bhagavad-gītā As It Is",
        "donor": "Rajesh Sharma",
        "donor_location": "Visakhapatnam, AP",
        "recipient": "Dr. Amit Verma",
        "recipient_location": "Vizianagaram, AP",
        "recipient_contact": "+91 98480 12345",
        "date_gifted": "2026-04-10",
        "status": "Reading & Benefiting",
        "next_recipients": [],
        "notes": "Gifted at clinic. Dr. Amit reads Chapter 2 during lunch break."
    },
    {
        "chain_id": "BK-0001-B",
        "parent_chain_id": "BK-0001",
        "generation": 2,
        "year": 2026,
        "commitment_year": None,
        "book": "Bhagavad-gītā As It Is",
        "donor": "Rajesh Sharma",
        "donor_location": "Visakhapatnam, AP",
        "recipient": "Pooja Sharma",
        "recipient_location": "Kakinada, AP",
        "recipient_contact": "+91 99123 54321",
        "date_gifted": "2026-04-12",
        "status": "Completed (Sponsored 2 New Books)",
        "next_recipients": ["V. Ramanathan", "Meena Kumari"],
        "notes": "Pooja felt inspired during Janmashtami and sponsored two more copies for her family."
    },
    {
        "chain_id": "BK-0001-B1",
        "parent_chain_id": "BK-0001-B",
        "generation": 3,
        "year": 2026,
        "commitment_year": None,
        "book": "Bhagavad-gītā As It Is",
        "donor": "Pooja Sharma",
        "donor_location": "Kakinada, AP",
        "recipient": "V. Ramanathan",
        "recipient_location": "Vijayawada, AP",
        "recipient_contact": "+91 94400 98765",
        "date_gifted": "2026-09-05",
        "status": "Reading & Benefiting",
        "next_recipients": [],
        "notes": "Ramanathan ji placed the book in his home shrine."
    },
    {
        "chain_id": "BK-0001-B2",
        "parent_chain_id": "BK-0001-B",
        "generation": 3,
        "year": 2026,
        "commitment_year": None,
        "book": "Bhagavad-gītā As It Is",
        "donor": "Pooja Sharma",
        "donor_location": "Kakinada, AP",
        "recipient": "Meena Kumari",
        "recipient_location": "Rajahmundry, AP",
        "recipient_contact": "+91 98850 67890",
        "date_gifted": "2026-09-07",
        "status": "Reading & Benefiting",
        "next_recipients": [],
        "notes": "Meena reads to her grandchildren in the evening."
    },
    {
        "chain_id": "BK-0002",
        "parent_chain_id": None,
        "generation": 1,
        "year": 2026,
        "commitment_year": 1,
        "book": "Bhagavad-gītā As It Is",
        "donor": "Bhakta Mayank (Founding Devotee 002)",
        "donor_location": "Mumbai, MH",
        "recipient": "Vikram Patil",
        "recipient_location": "Pune, MH",
        "recipient_contact": "+91 97654 32109",
        "date_gifted": "2026-02-10",
        "status": "Completed (Sponsored 2 New Books)",
        "next_recipients": ["Sunita Kulkarni", "Deepak Joshi"],
        "notes": "Vikram read the Gītā cover-to-cover and sponsored 2 copies."
    },
    {
        "chain_id": "BK-0002-A",
        "parent_chain_id": "BK-0002",
        "generation": 2,
        "year": 2026,
        "commitment_year": None,
        "book": "Bhagavad-gītā As It Is",
        "donor": "Vikram Patil",
        "donor_location": "Pune, MH",
        "recipient": "Sunita Kulkarni",
        "recipient_location": "Kolhapur, MH",
        "recipient_contact": "+91 98220 54321",
        "date_gifted": "2026-08-15",
        "status": "Reading & Benefiting",
        "next_recipients": [],
        "notes": "Sunita received the book on Independence Day."
    },
    {
        "chain_id": "BK-0002-B",
        "parent_chain_id": "BK-0002",
        "generation": 2,
        "year": 2026,
        "commitment_year": None,
        "book": "Bhagavad-gītā As It Is",
        "donor": "Vikram Patil",
        "donor_location": "Pune, MH",
        "recipient": "Deepak Joshi",
        "recipient_location": "Pune, MH",
        "recipient_contact": "+91 99230 45678",
        "date_gifted": "2026-08-18",
        "status": "Pending Follow-up",
        "next_recipients": [],
        "notes": "Gifted at tech park office; Deepak expressed appreciation."
    },
    {
        "chain_id": "BK-0003",
        "parent_chain_id": None,
        "generation": 1,
        "year": 2026,
        "commitment_year": 1,
        "book": "Śrīmad-Bhāgavatam (Canto 1)",
        "donor": "Radhika Devi Dasi (Founding Devotee 003)",
        "donor_location": "Bengaluru, KA",
        "recipient": "Ananya Rao",
        "recipient_location": "Mysuru, KA",
        "recipient_contact": "+91 94800 11223",
        "date_gifted": "2026-03-01",
        "status": "Reading & Benefiting",
        "next_recipients": [],
        "notes": "Ananya is reading Queen Kunti's prayers."
    },
    {
        "chain_id": "BK-0004",
        "parent_chain_id": None,
        "generation": 1,
        "year": 2026,
        "commitment_year": 1,
        "book": "Bhagavad-gītā As It Is",
        "donor": "Govinda Priya Das (Founding Devotee 004)",
        "donor_location": "Kolkata, WB",
        "recipient": "Sourav Banerjee",
        "recipient_location": "Howrah, WB",
        "recipient_contact": "+91 98300 99887",
        "date_gifted": "2026-03-25",
        "status": "Pending Follow-up",
        "next_recipients": [],
        "notes": "Gifted on Gaura Purnima."
    },
    {
        "chain_id": "BK-0005",
        "parent_chain_id": None,
        "generation": 1,
        "year": 2026,
        "commitment_year": 1,
        "book": "Bhagavad-gītā As It Is",
        "donor": "Krishna Sevak Das (Founding Devotee 005)",
        "donor_location": "Hyderabad, TS",
        "recipient": "Srinivas Reddy",
        "recipient_location": "Warangal, TS",
        "recipient_contact": "+91 98490 33445",
        "date_gifted": "2026-04-05",
        "status": "Reading & Benefiting",
        "next_recipients": [],
        "notes": "Placed in living room; reads slokas together with family."
    }
]


class RegisterDataManager:
    def __init__(self, filepath: str = DEFAULT_DATA_FILE):
        self.filepath = filepath
        self._ensure_file()

    def _ensure_file(self):
        if not os.path.exists(self.filepath):
            self.save_all(SAMPLE_RECORDS)

    def load_all(self) -> List[Dict[str, Any]]:
        try:
            with open(self.filepath, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            return SAMPLE_RECORDS

    def save_all(self, records: List[Dict[str, Any]]):
        with open(self.filepath, "w", encoding="utf-8") as f:
            json.dump(records, f, indent=2, ensure_ascii=False)

    def add_record(self, record: Dict[str, Any]) -> bool:
        records = self.load_all()
        # Verify unique chain_id
        for r in records:
            if r["chain_id"].strip().upper() == record["chain_id"].strip().upper():
                return False
        records.append(record)
        self.save_all(records)
        return True

    def create_two_book_chain(
        self,
        parent_chain_id: str,
        sponsor_name: str,
        sponsor_location: str,
        recipient_1: Dict[str, Any],
        recipient_2: Dict[str, Any]
    ) -> bool:
        """
        Critical Business Rule: When a recipient voluntarily steps forward to sponsor 2 books,
        this creates two separate child distribution records (e.g. BK-0001-A and BK-0001-B),
        updates the parent record status to 'Completed (Sponsored 2 New Books)',
        and increments the generation level.
        """
        records = self.load_all()
        parent = None
        for r in records:
            if r["chain_id"] == parent_chain_id:
                parent = r
                break
                
        if not parent:
            return False

        parent_gen = parent.get("generation", 1)
        child_gen = parent_gen + 1
        
        # Child 1
        child_id_1 = f"{parent_chain_id}-A"
        suffix = 1
        while any(r["chain_id"] == child_id_1 for r in records):
            suffix += 1
            child_id_1 = f"{parent_chain_id}-A{suffix}"
            
        record_1 = {
            "chain_id": child_id_1,
            "parent_chain_id": parent_chain_id,
            "generation": child_gen,
            "year": datetime.now().year,
            "commitment_year": None,
            "book": recipient_1.get("book", "Bhagavad-gītā As It Is"),
            "donor": sponsor_name,
            "donor_location": sponsor_location,
            "recipient": recipient_1["name"],
            "recipient_location": recipient_1.get("location", ""),
            "recipient_contact": recipient_1.get("contact", ""),
            "date_gifted": recipient_1.get("date_gifted", datetime.now().strftime("%Y-%m-%d")),
            "status": "Reading & Benefiting",
            "next_recipients": [],
            "notes": recipient_1.get("notes", f"Voluntary gift 1 sponsored by {sponsor_name}")
        }

        # Child 2
        child_id_2 = f"{parent_chain_id}-B"
        suffix = 1
        while any(r["chain_id"] == child_id_2 for r in records) or child_id_2 == child_id_1:
            suffix += 1
            child_id_2 = f"{parent_chain_id}-B{suffix}"

        record_2 = {
            "chain_id": child_id_2,
            "parent_chain_id": parent_chain_id,
            "generation": child_gen,
            "year": datetime.now().year,
            "commitment_year": None,
            "book": recipient_2.get("book", "Bhagavad-gītā As It Is"),
            "donor": sponsor_name,
            "donor_location": sponsor_location,
            "recipient": recipient_2["name"],
            "recipient_location": recipient_2.get("location", ""),
            "recipient_contact": recipient_2.get("contact", ""),
            "date_gifted": recipient_2.get("date_gifted", datetime.now().strftime("%Y-%m-%d")),
            "status": "Reading & Benefiting",
            "next_recipients": [],
            "notes": recipient_2.get("notes", f"Voluntary gift 2 sponsored by {sponsor_name}")
        }

        # Update parent record
        parent["status"] = "Completed (Sponsored 2 New Books)"
        parent["next_recipients"] = [recipient_1["name"], recipient_2["name"]]

        records.append(record_1)
        records.append(record_2)
        self.save_all(records)
        return True

    def update_record(self, chain_id: str, updated_fields: Dict[str, Any]) -> bool:
        records = self.load_all()
        found = False
        for r in records:
            if r["chain_id"] == chain_id:
                r.update(updated_fields)
                found = True
                break
        if found:
            self.save_all(records)
        return found

    def delete_record(self, chain_id: str) -> bool:
        records = self.load_all()
        new_records = [r for r in records if r["chain_id"] != chain_id]
        if len(new_records) != len(records):
            self.save_all(new_records)
            return True
        return False

    def reset_to_sample(self):
        self.save_all(SAMPLE_RECORDS)

    def get_dataframe(self) -> pd.DataFrame:
        records = self.load_all()
        return pd.DataFrame(records)

    def get_summary_metrics(self) -> Dict[str, Any]:
        records = self.load_all()
        total_books = len(records)
        gen1_books = len([r for r in records if r.get("generation", 1) == 1])
        voluntary_books = total_books - gen1_books
        
        completed_onward = len([r for r in records if "Completed" in r.get("status", "")])
        reading_benefiting = len([r for r in records if "Reading" in r.get("status", "")])
        pending = len([r for r in records if "Pending" in r.get("status", "")])
        
        recipients = set(r.get("recipient", "").strip() for r in records if r.get("recipient"))
        donors = set(r.get("donor", "").strip() for r in records if r.get("donor"))
        cities = set(r.get("recipient_location", "").strip() for r in records if r.get("recipient_location"))
        
        max_gen = max([r.get("generation", 1) for r in records], default=1)
        voluntary_conversion_rate = round((completed_onward / max(1, total_books)) * 100, 1)

        return {
            "total_books_distributed": total_books,
            "founding_devotee_seeds": gen1_books,
            "voluntary_onward_books": voluntary_books,
            "completed_2_book_chains": completed_onward,
            "currently_reading": reading_benefiting,
            "pending_followup": pending,
            "unique_households_reached": len(recipients),
            "unique_donors": len(donors),
            "cities_reached": len(cities),
            "max_generation_depth": max_gen,
            "voluntary_conversion_rate": voluntary_conversion_rate
        }

    def build_network_tree(self) -> List[Dict[str, Any]]:
        """
        Organizes flat records into tree roots and hierarchical children.
        """
        records = self.load_all()
        id_map = {r["chain_id"]: dict(r, children=[]) for r in records}
        roots = []
        
        for r in records:
            parent_id = r.get("parent_chain_id")
            if parent_id and parent_id in id_map:
                id_map[parent_id]["children"].append(id_map[r["chain_id"]])
            else:
                roots.append(id_map[r["chain_id"]])
                
        return roots

    def query_ai_insights(self, query: str) -> str:
        """
        Natural Language Chain Assistant:
        Answers queries accurately directly from verified application records.
        """
        q = query.lower()
        records = self.load_all()
        summary = self.get_summary_metrics()
        
        if "how many books" in q or "total books" in q:
            return (
                f"**Total Books Distributed**: **{summary['total_books_distributed']} books** have been gifted free of cost so far.\n\n"
                f"- **Founding Seeds (Gen 1)**: {summary['founding_devotee_seeds']}\n"
                f"- **Voluntary Chain Gifts (Gen 2+)**: {summary['voluntary_onward_books']}\n"
                f"- **Unique Households Reached**: {summary['unique_households_reached']}"
            )
            
        if "completed" in q or "sponsored two" in q or "2 new" in q or "2 books" in q:
            completed_records = [r for r in records if "Completed" in r.get("status", "")]
            lines = [f"- **{r['recipient']}** (Chain `{r['chain_id']}`): Sponsored 2 new books → gifted to {', '.join(r.get('next_recipients', []))}" for r in completed_records]
            return f"**Chains with Completed 2-Book Sponsorships ({len(completed_records)})**:\n\n" + "\n".join(lines)
            
        if "founding" in q or "15" in q or "seeds" in q:
            gen1 = [r for r in records if r.get("generation", 1) == 1]
            return (
                f"**Founding Devotee Status**:\n\n"
                f"Currently, **{len(gen1)} founding chains** are actively recorded in the system. "
                f"Each founding devotee commits to 1 fresh book every year for 10 years (150 total guaranteed seeds)."
            )

        if "city" in q or "cities" in q or "pune" in q or "visakhapatnam" in q:
            city_counts = {}
            for r in records:
                loc = r.get("recipient_location", "Unknown")
                city_counts[loc] = city_counts.get(loc, 0) + 1
            sorted_cities = sorted(city_counts.items(), key=lambda x: x[1], reverse=True)
            lines = [f"- **{loc}**: {count} recipient home(s)" for loc, count in sorted_cities]
            return f"**Geographic Reach Across Cities ({len(city_counts)} locations)**:\n\n" + "\n".join(lines)

        if "pending" in q or "follow" in q or "inactive" in q:
            pending = [r for r in records if "Pending" in r.get("status", "")]
            lines = [f"- Chain `{r['chain_id']}`: {r['recipient']} ({r['recipient_location']}) - Gifted on {r['date_gifted']}" for r in pending]
            return (
                f"**Gentle Follow-up Opportunities ({len(pending)})**:\n\n"
                + "\n".join(lines)
                + "\n\n*(Note: Prabhupāda's principle is voluntary love and inspiration, zero obligation or pressure!)*"
            )

        # Default summary response
        return (
            f"**Book Seva Mission Summary**:\n\n"
            f"- **Total Books Distributed**: {summary['total_books_distributed']}\n"
            f"- **Founding Seeds**: {summary['founding_devotee_seeds']} | **Voluntary Multiplied**: {summary['voluntary_onward_books']}\n"
            f"- **Unique Households**: {summary['unique_households_reached']} | **Cities**: {summary['cities_reached']}\n"
            f"- **Deepest Generation Reached**: Generation {summary['max_generation_depth']}\n"
            f"- **Voluntary 2-Book Conversion**: {summary['voluntary_conversion_rate']}%\n\n"
            f"You can ask me about specific cities, completed sponsorships, founding devotees, or follow-up status!"
        )
