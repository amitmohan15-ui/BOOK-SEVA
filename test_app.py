"""
test_app.py - Verification tests for Book Seva core engines
"""
import unittest
import simulation
from data_manager import RegisterDataManager
from auth_manager import AuthManager


class TestBookSeva(unittest.TestCase):
    def test_benchmark_calculation(self):
        table = simulation.get_theoretical_benchmark_table()
        self.assertEqual(len(table), 10)
        self.assertEqual(int(table.iloc[0]["Cumulative Books Distributed"]), 15)
        self.assertEqual(int(table.iloc[1]["Cumulative Books Distributed"]), 60)
        self.assertEqual(int(table.iloc[9]["Cumulative Books Distributed"]), 30540)
        print("✓ 10-Year 30,540 Benchmark Test Passed!")

    def test_dynamic_simulation(self):
        params = simulation.SimulationParameters(
            initial_devotees=10,
            books_per_devotee_annual=1,
            commitment_years=10,
            voluntary_rate=0.4,
            books_per_voluntary_sponsor=2,
            cycle_time_years=1,
            total_horizon_years=10
        )
        df = simulation.run_compounding_simulation(params)
        self.assertEqual(len(df), 10)
        self.assertFalse(df.isna().any().any())
        self.assertGreater(df.iloc[-1]["Cumulative_Total_Books"], 100)
        print("✓ Dynamic Compounding Simulation Test Passed!")

    def test_data_manager_two_book_chain(self):
        dm = RegisterDataManager("test_register.json")
        try:
            records = dm.load_all()
            initial_count = len(records)
            
            # Create a 2-book chain on BK-0001
            success = dm.create_two_book_chain(
                parent_chain_id="BK-0001",
                sponsor_name="Test Sponsor",
                sponsor_location="Test City",
                recipient_1={"name": "Test Child 1", "book": "Bhagavad-gītā", "location": "City 1"},
                recipient_2={"name": "Test Child 2", "book": "Bhagavad-gītā", "location": "City 2"}
            )
            self.assertTrue(success)
            new_records = dm.load_all()
            self.assertEqual(len(new_records), initial_count + 2)
            
            # Check tree building
            tree = dm.build_network_tree()
            self.assertGreater(len(tree), 0)
            
            # Check AI query
            ai_ans = dm.query_ai_insights("How many books distributed?")
            self.assertIn("Total Books Distributed", ai_ans)
            print("✓ 2-Book Chain & Tree Hierarchy Test Passed!")
        finally:
            import os
            if os.path.exists("test_register.json"):
                os.remove("test_register.json")

    def test_auth_manager_registration(self):
        am = AuthManager("test_users.json")
        try:
            # Rejection on unaccepted mission
            ok, msg, u = am.register_user(
                name="New Devotee",
                email="new@test.com",
                mobile="1234567890",
                city="Pune",
                temple="ISKCON",
                role="Chain Sponsor",
                mission_accepted=False
            )
            self.assertFalse(ok)
            
            # Success on accepted mission
            ok2, msg2, u2 = am.register_user(
                name="New Devotee",
                email="new@test.com",
                mobile="1234567890",
                city="Pune",
                temple="ISKCON",
                role="Chain Sponsor",
                mission_accepted=True
            )
            self.assertTrue(ok2)
            self.assertTrue(u2["book_seva_id"].startswith("BS-U-"))
            print("✓ Devotee Registration & RBAC Test Passed!")
        finally:
            import os
            if os.path.exists("test_users.json"):
                os.remove("test_users.json")


if __name__ == "__main__":
    unittest.main()
