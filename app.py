"""
app.py - Book Seva: One Book, Two New Gifts, An Endless Chain
A 10-Year Digital Book Distribution Initiative for Srila Prabhupada's Mission.
Mobile-first Progressive Web App deployable to Streamlit Community Cloud and GitHub.
"""
import streamlit as st
import pandas as pd
import altair as alt
from datetime import datetime

# Local modules
import simulation
from data_manager import RegisterDataManager
from auth_manager import AuthManager
import pwa_helper

# Page configuration
st.set_page_config(
    page_title="Book Seva – Chain of Devotional Giving",
    page_icon="🪷",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Inject PWA headers (Manifest, Service Worker, Meta tags)
pwa_helper.inject_pwa_headers()

# Custom Devotional CSS Styling
st.markdown("""
<style>
    /* Devotional Palette */
    :root {
        --primary-saffron: #E65100;
        --secondary-saffron: #FF9800;
        --warm-bg: #FFFDF9;
        --card-bg: #FFFFFF;
        --text-dark: #2D1810;
    }

    .main-title {
        font-family: 'Georgia', serif;
        color: #E65100;
        text-align: center;
        font-weight: 800;
        margin-bottom: 0px;
    }

    .sub-title {
        text-align: center;
        color: #5D4037;
        font-size: 1.15rem;
        margin-top: 2px;
        margin-bottom: 20px;
        font-style: italic;
    }

    .metric-card {
        background: linear-gradient(135deg, #FFFFFF 0%, #FFF8E1 100%);
        border: 1px solid #FFE082;
        border-radius: 12px;
        padding: 16px;
        box-shadow: 0 2px 6px rgba(230, 81, 0, 0.08);
        text-align: center;
    }

    .metric-val {
        font-size: 2rem;
        font-weight: 800;
        color: #E65100;
    }

    .metric-label {
        font-size: 0.9rem;
        color: #5D4037;
        font-weight: 600;
    }

    .badge-gen1 {
        background-color: #FFE082;
        color: #E65100;
        padding: 3px 8px;
        border-radius: 12px;
        font-size: 11px;
        font-weight: 700;
    }

    .badge-gen2 {
        background-color: #C8E6C9;
        color: #2E7D32;
        padding: 3px 8px;
        border-radius: 12px;
        font-size: 11px;
        font-weight: 700;
    }

    .badge-gen3 {
        background-color: #BBDEFB;
        color: #1565C0;
        padding: 3px 8px;
        border-radius: 12px;
        font-size: 11px;
        font-weight: 700;
    }

    .tree-card {
        background: #FFFFFF;
        border-left: 5px solid #E65100;
        border-radius: 8px;
        padding: 14px 18px;
        margin-bottom: 12px;
        box-shadow: 0 1px 4px rgba(0,0,0,0.06);
    }

    .quote-box {
        background-color: #FFF3E0;
        border-left: 5px solid #FF9800;
        padding: 14px 18px;
        border-radius: 6px;
        margin: 15px 0;
        color: #4E342E;
        font-style: italic;
    }
</style>
""", unsafe_allow_html=True)

# Initialize Session State Managers
if "data_mgr" not in st.session_state:
    st.session_state.data_mgr = RegisterDataManager()
if "auth_mgr" not in st.session_state:
    st.session_state.auth_mgr = AuthManager()

# Authentication state: None means not logged in yet
if "current_user" not in st.session_state:
    st.session_state.current_user = None

# Onboarding step tracker for first-time Google users
if "google_auth_pending" not in st.session_state:
    st.session_state.google_auth_pending = None

data_mgr: RegisterDataManager = st.session_state.data_mgr
auth_mgr: AuthManager = st.session_state.auth_mgr
current_user = st.session_state.current_user

# ==============================================================================
# FIRST-TIME LOGIN / GOOGLE AUTHENTICATION SCREEN (When not signed in)
# ==============================================================================
if current_user is None:
    st.markdown("""
    <div style="text-align: center; padding: 25px 10px 10px 10px;">
        <h1 style="font-size: 52px; margin-bottom: 0;">🪷</h1>
        <h1 class="main-title" style="font-size: 2.8rem;">BOOK SEVA</h1>
        <p class="sub-title" style="font-size: 1.25rem;">
            One Book. Two New Gifts. An Endless Chain.<br>
            <span style="font-size: 0.95rem; font-weight: normal; color: #795548;">A 10-Year Digital Book Distribution Initiative Inspired by Śrīla Prabhupāda</span>
        </p>
    </div>
    """, unsafe_allow_html=True)

    col_center1, col_center2, col_center3 = st.columns([1, 2, 1])
    
    with col_center2:
        st.markdown("""
        <div style="background: #FFFFFF; border: 1px solid #FFE082; border-radius: 16px; padding: 24px; box-shadow: 0 4px 14px rgba(230,81,0,0.1); margin-bottom: 25px;">
            <h3 style="color: #E65100; margin-top: 0; text-align: center;">🙏 Welcome, Devotee</h3>
            <p style="color: #5D4037; font-size: 14px; text-align: center; margin-bottom: 20px;">
                "Every home a place of Krishna consciousness. Every book a seed of devotion. 
                Every recipient a future distributor of transcendental knowledge."
            </p>
        """, unsafe_allow_html=True)

        auth_tab1, auth_tab2 = st.tabs(["🔐 Sign in with Google", "🌟 Demo / Existing Devotees"])

        with auth_tab1:
            st.markdown("""
            <div style="text-align: center; margin-bottom: 15px;">
                <span style="font-size: 14px; color: #555;">Sign in with your verified Google account to access your personal seva dashboard or register for the first time:</span>
            </div>
            """, unsafe_allow_html=True)

            # Simulated / Real Google OAuth Entry
            with st.form("google_oauth_form"):
                g_email = st.text_input("Google Email Address:", placeholder="your.name@gmail.com")
                g_name = st.text_input("Your Name (as on Google Profile):", placeholder="e.g. Radheshyam Das / Amit Mohan")
                
                # Google Sign-in styled button
                st.markdown("""
                <div style="display: flex; justify-content: center; margin: 10px 0;">
                    <img src="https://upload.wikimedia.org/wikipedia/commons/5/53/Google_%22G%22_Logo.svg" width="20" style="vertical-align: middle; margin-right: 8px;">
                    <span style="font-weight: 600; color: #444; font-size: 14px;">Google Identity Service</span>
                </div>
                """, unsafe_allow_html=True)
                
                submit_google = st.form_submit_button("Continue with Google", use_container_width=True)

                if submit_google:
                    if not g_email.strip() or "@" not in g_email:
                        st.error("Please enter a valid Google email address.")
                    elif not g_name.strip():
                        st.error("Please enter your name as on your Google profile.")
                    else:
                        clean_email = g_email.strip().lower()
                        existing_user = auth_mgr.get_user_by_email(clean_email)
                        if existing_user:
                            st.session_state.current_user = existing_user
                            st.success(f"Hare Krishna {existing_user['name']}! Logged in successfully via Google.")
                            st.rerun()
                        else:
                            # Flag for first-time registration onboarding
                            st.session_state.google_auth_pending = {
                                "email": clean_email,
                                "name": g_name.strip()
                            }
                            st.rerun()

            # If user entered Google credentials for the first time, show onboarding wizard
            if st.session_state.google_auth_pending:
                pending = st.session_state.google_auth_pending
                st.markdown("---")
                st.info(f"✨ **First-Time Google Sign-in Detected!**\nVerified Google Email: `{pending['email']}`.\nPlease complete your one-time Book Seva profile registration below.")

                with st.form("first_time_registration_wizard"):
                    st.markdown("#### 1. Complete Your Profile")
                    w_name = st.text_input("Full Name:", value=pending["name"])
                    w_mobile = st.text_input("Mobile / WhatsApp Number (optional):", placeholder="+91 98765 43210")
                    w_city = st.text_input("City & State:*", placeholder="e.g. Visakhapatnam, AP")
                    w_temple = st.text_input("ISKCON Centre / Temple (optional):", placeholder="e.g. Hare Krishna Movement Vizag")

                    st.markdown("#### 2. Select Your Participation Role")
                    w_role = st.selectbox("Role:*", [
                        "Founding Devotee",
                        "Chain Sponsor",
                        "Book Recipient",
                        "Seva Coordinator"
                    ])

                    st.markdown("#### 3. Sacred Mission & Principles Acceptance")
                    st.markdown("""
                    <div style="background: #FFF8E1; border: 1px solid #FFE082; padding: 12px; border-radius: 8px; font-size: 13px;">
                        • All books are gifted 100% free with zero payment expected.<br>
                        • Recipients are encouraged to sponsor 2 new books only when financially comfortable.<br>
                        • No pressure or compulsory deadlines will ever be imposed on anyone.
                    </div>
                    """, unsafe_allow_html=True)
                    accept_declaration = st.checkbox("I solemnly accept the Sacred Mission & Guiding Principles (v1.0-2026)*", value=False)

                    submit_first_time = st.form_submit_button("🌸 Complete Registration & Issue Book Seva ID", use_container_width=True)

                    if submit_first_time:
                        if not w_city.strip():
                            st.error("Please enter your city and state.")
                        elif not accept_declaration:
                            st.error("You must accept the sacred mission principles to proceed.")
                        else:
                            ok, msg, new_user = auth_mgr.register_user(
                                name=w_name.strip(),
                                email=pending["email"],
                                mobile=w_mobile.strip(),
                                city=w_city.strip(),
                                temple=w_temple.strip(),
                                role=w_role,
                                mission_accepted=True
                            )
                            if ok and new_user:
                                st.session_state.current_user = new_user
                                st.session_state.google_auth_pending = None
                                st.balloons()
                                st.success(f"🎉 Hare Krishna! Registration complete! Your Book Seva ID is **{new_user['book_seva_id']}**.")
                                st.rerun()
                            else:
                                st.error(msg)

        with auth_tab2:
            st.markdown("**Quick Sign-in as Pre-registered Founding Devotees (1–15) or Admin:**")
            all_users = auth_mgr.load_all()
            user_options = {f"{u['name']} ({u['role']} - {u['book_seva_id']})": u for u in all_users}
            demo_user_key = st.selectbox("Select Account:", list(user_options.keys()))
            if st.button("Sign in with Selected Account", use_container_width=True):
                st.session_state.current_user = user_options[demo_user_key]
                st.rerun()

        st.markdown("</div>", unsafe_allow_html=True)

        # Guest preview button
        if st.button("📖 Continue as Guest (Read Mission & Scenarios)", use_container_width=True):
            guest_user = {
                "book_seva_id": "GUEST",
                "name": "Guest Visitor",
                "email": "guest@bookseva.org",
                "role": "Book Recipient",
                "city": "Global",
                "temple": "General Visitor",
                "is_founding_devotee": False
            }
            st.session_state.current_user = guest_user
            st.rerun()

    # Stop rendering the rest of the application until logged in
    st.stop()

# ==============================================================================
# SIDEBAR: User Identity, Role Switcher, and PWA Install Callout
# ==============================================================================
with st.sidebar:
    st.markdown("### 🪷 **BOOK SEVA**")
    st.caption("One Book. Two Gifts. An Endless Chain.")
    st.markdown("---")

    # Current User Profile Card
    st.markdown(f"**Devotee**: {current_user['name']}")
    st.markdown(f"**Book Seva ID**: `{current_user['book_seva_id']}`")
    st.markdown(f"**Role**: `{current_user['role']}`")
    if current_user.get("is_founding_devotee"):
        st.success(f"🌟 Founding Devotee #{current_user.get('founding_devotee_number', 1)} of 15")
    st.caption(f"📍 {current_user.get('city', 'Visakhapatnam, AP')}")
    st.caption(f"📧 Google: `{current_user.get('email', '')}`")

    # Sign Out Button
    if st.button("🚪 Sign Out", use_container_width=True):
        st.session_state.current_user = None
        st.session_state.google_auth_pending = None
        st.rerun()

    with st.expander("🔄 Switch Account", expanded=False):
        all_users = auth_mgr.load_all()
        user_options = {f"{u['name']} ({u['role']} - {u['book_seva_id']})": u for u in all_users}
        selected_user_key = st.selectbox("Select Active Devotee:", list(user_options.keys()))
        if st.button("Switch Account", use_container_width=True):
            st.session_state.current_user = user_options[selected_user_key]
            st.rerun()

    st.markdown("---")

    # Navigation menu
    menu = st.radio(
        "Navigation",
        [
            "🌟 Mission & Sacred Flow",
            "📊 Seva Dashboard",
            "📈 Compounding Calculator",
            "📖 Distribution Register",
            "🌳 Digital Chain Tree",
            "💌 Gifting Kit & AI Assistant",
            "👤 Devotee Registration",
            "📱 Mobile App (PWA)"
        ]
    )

    st.markdown("---")
    st.markdown("""
    <div style="font-size: 12px; color: #795548; text-align: center;">
        ISKCON Gambheeram Visakhapatnam<br>
        Hare Krishna Movement Vizag<br>
        <em>For the pleasure of Śrīla Prabhupāda</em>
    </div>
    """, unsafe_allow_html=True)


# ==============================================================================
# HEADER BANNER
# ==============================================================================
col_h1, col_h2 = st.columns([1, 6])
with col_h1:
    st.markdown("<h1 style='font-size: 55px; margin: 0; text-align: center;'>🪷</h1>", unsafe_allow_html=True)
with col_h2:
    st.markdown("<h2 class='main-title'>BOOK SEVA</h2>", unsafe_allow_html=True)
    st.markdown("<p class='sub-title'>One Book. Two New Gifts. An Endless Chain — Taking Śrīla Prabhupāda’s Mission to Every Home</p>", unsafe_allow_html=True)

st.markdown("---")


# ==============================================================================
# MODULE 1: MISSION & SACRED FLOW
# ==============================================================================
if menu == "🌟 Mission & Sacred Flow":
    st.markdown("### 🕊️ The Sacred Vision: A 10-Year Devotional Commitment")
    
    st.markdown("""
    <div class="quote-box">
        "One of the greatest pleasures of Śrīla Prabhupāda was the distribution of transcendental literature, 
        especially Śrīmad-Bhāgavatam and Bhagavad-gītā. He wanted these divine teachings to reach every town, 
        village and household.<br><br>
        <strong>Every home a place of Krishna consciousness. Every book a seed of devotion. 
        Every recipient a future distributor of transcendental knowledge.</strong>"
    </div>
    """, unsafe_allow_html=True)

    # Key statistics cards
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.markdown("<div class='metric-card'><div class='metric-val'>15</div><div class='metric-label'>Founding Devotees</div></div>", unsafe_allow_html=True)
    with c2:
        st.markdown("<div class='metric-card'><div class='metric-val'>10</div><div class='metric-label'>Years Commitment</div></div>", unsafe_allow_html=True)
    with c3:
        st.markdown("<div class='metric-card'><div class='metric-val'>2</div><div class='metric-label'>New Books Encouraged</div></div>", unsafe_allow_html=True)
    with c4:
        st.markdown("<div class='metric-card'><div class='metric-val'>30,540</div><div class='metric-label'>Potential 10-Yr Reach</div></div>", unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("### 🔄 Process Flow: One Book → Two Gifts → Endless Chain")
    
    st.markdown("""
    ```mermaid
    flowchart TD
        FD["15 Founding Devotees Commit for 10 Years"] --> SP["Each Devotee Sponsors 1 Book Annually"]
        SP --> BK["Transcendental Book: Bhagavad-gītā or Śrīmad-Bhāgavatam"]
        BK --> GF["Gift Book Completely FREE to Recipient"]
        GF --> EX["Explain the 2-Book Voluntary Chain Reaction"]
        EX --> RD["Recipient Reads, Understands & Benefits"]
        RD --> DEC{"Is Recipient Inspired & Financially Comfortable?"}
        
        DEC -- "Yes! Feeling Inspired" --> SP2["Recipient Voluntarily Sponsors 2 New Books"]
        DEC -- "Not Yet / Reading" --> NP["No Pressure! Keep & Cherish Book. Follow-up Later"]
        
        SP2 --> G2["Gift 2 Books to 2 New Households"]
        G2 --> REG["Record Both Recipients in Living Chain Register"]
        REG --> REP["Each New Recipient Becomes a Potential Distributor"]
        REP --> DEC
    ```
    """)

    st.markdown("#### 🌟 The 5 Golden Principles")
    p1, p2 = st.columns(2)
    with p1:
        st.markdown("""
        1. **Completely Free Gifting**: Every recipient receives the book free of cost without expecting any payment.
        2. **Voluntary Onward Sponsorship**: When financially comfortable, the recipient is encouraged (never obligated) to sponsor two books for others.
        3. **No Pressure or Compulsion**: There are no compulsory deadlines. Gifting continues through inspiration and joy, not guilt or obligation.
        """)
    with p2:
        st.markdown("""
        4. **Transparent Chain Tracking**: Every book is registered with a traceable parent and child relation to celebrate the chain's growth.
        5. **Distribute Transcendental Knowledge**: The ultimate objective is not fundraising, but creating future book distributors for Śrīla Prabhupāda.
        """)

    st.markdown("---")
    st.markdown("#### 📚 Guided Sequence for Reading Śrīla Prabhupāda's Books")
    b1, b2, b3 = st.columns(3)
    with b1:
        st.info("📖 **Step 1: Bhagavad-gītā As It Is**\nThe ABCs of spiritual life. Complete science of the soul, karma, time, and surrender to Krishna.")
    with b2:
        st.warning("📜 **Step 2: Śrīmad-Bhāgavatam**\nThe ripened fruit of the Vedic tree of wisdom. 12 Cantos revealing the glories and pastimes of the Supreme Lord.")
    with b3:
        st.success("🌺 **Step 3: Śrī Caitanya-caritāmṛta**\nThe postgraduate study of transcendental love. The life, teachings, and ecstatic mercy of Śrī Caitanya Mahāprabhu.")


# ==============================================================================
# MODULE 2: SEVA DASHBOARD (Individual & Central Admin)
# ==============================================================================
elif menu == "📊 Seva Dashboard":
    summary = data_mgr.get_summary_metrics()
    
    tab_ind, tab_cent = st.tabs(["👤 My Devotee Dashboard", "🌐 Central Mission Dashboard (Admin & Coordinator)"])
    
    with tab_ind:
        st.markdown(f"### 🪷 Welcome back, **{current_user['name']}**!")
        st.caption(f"Role: **{current_user['role']}** | ID: `{current_user['book_seva_id']}` | Location: {current_user.get('city', 'Visakhapatnam, AP')}")

        records = data_mgr.load_all()
        my_records = [r for r in records if current_user['name'] in r.get('donor', '')]
        my_books = len(my_records)
        my_recipients = len(set(r.get('recipient') for r in my_records if r.get('recipient')))
        my_completed_chains = len([r for r in my_records if "Completed" in r.get('status', '')])
        
        m1, m2, m3, m4 = st.columns(4)
        with m1:
            st.metric("Books Gifted Directly", f"{my_books} Books")
        with m2:
            st.metric("Recipients Reached", f"{my_recipients} Homes")
        with m3:
            st.metric("2-Book Chains Completed", f"{my_completed_chains} Chains")
        with m4:
            st.metric("10-Year Annual Pledge", "Year 1 Active (2026)")

        st.markdown("#### 📋 My Direct Gifting Links")
        if my_records:
            df_my = pd.DataFrame(my_records)[["chain_id", "book", "recipient", "recipient_location", "date_gifted", "status"]]
            st.dataframe(df_my, use_container_width=True)
        else:
            st.info("You haven't recorded a direct book distribution yet. Click on **'Distribution Register'** to gift your first book!")

    with tab_cent:
        st.markdown("### 🌐 Central Mission Impact & Analytics")
        
        c1, c2, c3, c4, c5 = st.columns(5)
        with c1:
            st.metric("Total Books Distributed", f"{summary['total_books_distributed']}")
        with c2:
            st.metric("Founding Seeds", f"{summary['founding_devotee_seeds']}")
        with c3:
            st.metric("Voluntary Chains", f"{summary['voluntary_onward_books']}")
        with c4:
            st.metric("Households Reached", f"{summary['unique_households_reached']}")
        with c5:
            st.metric("Conversion Rate", f"{summary['voluntary_conversion_rate']}%")

        col_g1, col_g2 = st.columns(2)
        with col_g1:
            st.markdown("#### 🏙️ Distribution by City")
            records = data_mgr.load_all()
            city_data = {}
            for r in records:
                loc = r.get("recipient_location", "Unknown").split(",")[0].strip()
                city_data[loc] = city_data.get(loc, 0) + 1
            df_city = pd.DataFrame(list(city_data.items()), columns=["City", "Books Distributed"])
            
            chart_city = alt.Chart(df_city).mark_bar(color="#E65100").encode(
                x=alt.X("Books Distributed:Q", title="Books"),
                y=alt.Y("City:N", sort="-x", title="City"),
                tooltip=["City", "Books Distributed"]
            ).properties(height=250)
            st.altair_chart(chart_city, use_container_width=True)

        with col_g2:
            st.markdown("#### 🧬 Generation Depth Breakdown")
            gen_data = {}
            for r in records:
                g = f"Gen {r.get('generation', 1)}"
                gen_data[g] = gen_data.get(g, 0) + 1
            df_gen = pd.DataFrame(list(gen_data.items()), columns=["Generation", "Count"])
            chart_gen = alt.Chart(df_gen).mark_arc(innerRadius=45).encode(
                theta=alt.Theta("Count:Q"),
                color=alt.Color("Generation:N", scale=alt.Scale(scheme="oranges")),
                tooltip=["Generation", "Count"]
            ).properties(height=250)
            st.altair_chart(chart_gen, use_container_width=True)


# ==============================================================================
# MODULE 3: COMPOUNDING CALCULATOR & 10-YEAR MILESTONE
# ==============================================================================
elif menu == "📈 Compounding Calculator":
    st.markdown("### 📈 Compounding Devotional Giving & Network Multiplier")
    st.markdown("""
    The compounding engine illustrates how a humble, disciplined commitment of **15 devotees sponsoring 1 book each year** 
    multiplies when inspired recipients voluntarily pass forward the gift to **2 new people**.
    """)

    tab_calc, tab_benchmark, tab_scenarios = st.tabs([
        "🎛️ Interactive Compounding Simulator",
        "🎯 The 10-Year 30,540 Benchmark",
        "⚖️ Comparative Scenarios"
    ])

    with tab_calc:
        col_ctrl1, col_ctrl2, col_ctrl3 = st.columns(3)
        with col_ctrl1:
            devotees = st.slider("Founding Devotees:", min_value=1, max_value=50, value=15, step=1)
            commitment_yrs = st.slider("Annual Pledge Duration (Years):", min_value=5, max_value=15, value=10, step=1)
        with col_ctrl2:
            voluntary_pct = st.slider("Voluntary Conversion Rate (%):", min_value=5, max_value=100, value=35, step=5)
            books_per_sponsor = st.selectbox("Books Gifted per Voluntary Sponsor:", [1, 2], index=1)
        with col_ctrl3:
            horizon = st.slider("Projection Horizon (Years):", min_value=5, max_value=20, value=10, step=1)
            cycle_time = st.selectbox("Absorption / Propagation Cycle:", [1, 2], format_func=lambda x: f"{x} Year(s)")

        # Run simulation
        params = simulation.SimulationParameters(
            initial_devotees=devotees,
            books_per_devotee_annual=1,
            commitment_years=commitment_yrs,
            voluntary_rate=voluntary_pct / 100.0,
            books_per_voluntary_sponsor=books_per_sponsor,
            cycle_time_years=cycle_time,
            total_horizon_years=horizon
        )
        sim_df = simulation.run_compounding_simulation(params)

        final_row = sim_df.iloc[-1]
        c1, c2, c3, c4 = st.columns(4)
        with c1:
            st.metric("Total Books by Year " + str(horizon), f"{int(final_row['Cumulative_Total_Books']):,}")
        with c2:
            st.metric("Guaranteed Devotee Seeds", f"{int(final_row['Cumulative_Guaranteed']):,}")
        with c3:
            st.metric("Voluntary Chains Created", f"{int(final_row['Cumulative_Voluntary']):,}")
        with c4:
            st.metric("Impact Multiplier", f"{final_row['Multiplier']}x")

        # Interactive Altair Chart
        st.markdown("#### 📊 Cumulative Growth: Guaranteed Commitment vs Voluntary Compounding")
        chart_df = sim_df[["Year", "Cumulative_Guaranteed", "Cumulative_Voluntary", "Cumulative_Total_Books"]].melt(
            id_vars=["Year"],
            value_vars=["Cumulative_Guaranteed", "Cumulative_Voluntary"],
            var_name="Stream",
            value_name="Cumulative Books"
        )
        chart_df["Stream"] = chart_df["Stream"].map({
            "Cumulative_Guaranteed": "10-Year Guaranteed Seeds",
            "Cumulative_Voluntary": "Voluntary Chain Reactions"
        })

        chart = alt.Chart(chart_df).mark_area(opacity=0.7).encode(
            x=alt.X("Year:O", title="Year"),
            y=alt.Y("Cumulative Books:Q", title="Cumulative Books Distributed"),
            color=alt.Color("Stream:N", scale=alt.Scale(domain=["10-Year Guaranteed Seeds", "Voluntary Chain Reactions"], range=["#FFB74D", "#E65100"])),
            tooltip=["Year", "Stream", "Cumulative Books"]
        ).properties(height=380)
        st.altair_chart(chart, use_container_width=True)

        with st.expander("🔍 View Detailed Year-by-Year Simulation Table", expanded=False):
            st.dataframe(sim_df, use_container_width=True)

    with tab_benchmark:
        st.markdown("### 🏆 The Exact 15 Devotees → 10 Years → 2-Book Chain Reaction Benchmark")
        st.markdown("""
        When all **15 founding devotees** sponsor 1 fresh book every year for 10 years, and each recipient voluntarily 
        sponsors **2 books** in the following year, the initiative reaches **30,540 cumulative books**:
        """)
        benchmark_table = simulation.get_theoretical_benchmark_table()
        st.table(benchmark_table)

    with tab_scenarios:
        st.markdown("### ⚖️ Realistic Devotional Scenarios Comparison")
        st.markdown("""
        Recognizing that no recipient is obligated and participation depends on voluntary inspiration and financial comfort:
        """)
        scenarios_df = simulation.get_scenario_comparison(devotees=15, commitment_years=10, horizon_years=10)
        st.table(scenarios_df)


# ==============================================================================
# MODULE 4: BOOK DISTRIBUTION REGISTER (CRUD & 2-Book Chain)
# ==============================================================================
elif menu == "📖 Distribution Register":
    st.markdown("### 📖 Living Book Distribution Register")
    st.caption("Record and track every transcendental book gifted, parent chains, and 2-book voluntary reactions.")

    tab_table, tab_add_direct, tab_sponsor_two = st.tabs([
        "📋 Distribution Register & Export",
        "➕ Gift a New Book (Founding Seed / Direct)",
        "🌿 Log Voluntary 2-Book Chain Reaction"
    ])

    with tab_table:
        records = data_mgr.load_all()
        df = pd.DataFrame(records)

        # Filters
        f1, f2, f3 = st.columns(3)
        with f1:
            all_years = sorted(list(set(df["year"].dropna())), reverse=True)
            sel_year = st.selectbox("Filter by Year:", ["All"] + [str(y) for y in all_years])
        with f2:
            all_statuses = ["All"] + sorted(list(set(df["status"].dropna())))
            sel_status = st.selectbox("Filter by Status:", all_statuses)
        with f3:
            search_query = st.text_input("🔍 Search Recipient or Donor:")

        # Apply filters
        filtered_df = df.copy()
        if sel_year != "All":
            filtered_df = filtered_df[filtered_df["year"] == int(sel_year)]
        if sel_status != "All":
            filtered_df = filtered_df[filtered_df["status"] == sel_status]
        if search_query.strip():
            sq = search_query.strip().lower()
            filtered_df = filtered_df[
                filtered_df["recipient"].str.lower().str.contains(sq, na=False) |
                filtered_df["donor"].str.lower().str.contains(sq, na=False) |
                filtered_df["recipient_location"].str.lower().str.contains(sq, na=False)
            ]

        st.markdown(f"**Showing {len(filtered_df)} of {len(df)} Book Seva Records**")
        display_cols = ["chain_id", "generation", "book", "donor", "recipient", "recipient_location", "date_gifted", "status"]
        st.dataframe(filtered_df[display_cols], use_container_width=True)

        # CSV Download button
        csv_data = filtered_df.to_csv(index=False).encode('utf-8')
        st.download_button(
            label="📥 Export Register as CSV",
            data=csv_data,
            file_name=f"book_seva_register_{datetime.now().strftime('%Y%m%d')}.csv",
            mime="text/csv"
        )

    with tab_add_direct:
        st.markdown("#### ➕ Record a Direct Book Gifting (Gen 1 Seed or New Branch)")
        with st.form("add_direct_form", clear_on_submit=True):
            c1, c2 = st.columns(2)
            with c1:
                new_chain_id = st.text_input("Unique Chain ID:", value=f"BK-{len(data_mgr.load_all()) + 1:04d}")
                book_cat = st.selectbox("Book Category:", ["Bhagavad-gītā As It Is", "Śrīmad-Bhāgavatam (Set / Canto 1)", "Caitanya-caritāmṛta"])
                donor_name = st.text_input("Donor / Sponsor Name:", value=current_user["name"])
                donor_loc = st.text_input("Donor Location / Temple:", value=current_user.get("city", "Visakhapatnam, AP"))
            with c2:
                rec_name = st.text_input("Recipient Full Name:*")
                rec_loc = st.text_input("Recipient City / Location:*")
                rec_contact = st.text_input("Recipient Mobile / Contact (optional):")
                date_gift = st.date_input("Date Gifted:", value=datetime.today())
                is_free = st.checkbox("Book was gifted completely FREE without any payment", value=True)
                notes = st.text_area("Notes & Reflections:")

            submit_direct = st.form_submit_button("🌸 Record Book Distribution", use_container_width=True)
            if submit_direct:
                if not rec_name.strip() or not rec_loc.strip():
                    st.error("Please enter the recipient's name and city.")
                elif not is_free:
                    st.error("Prabhupāda's principle: Book must be gifted free of cost.")
                else:
                    new_rec = {
                        "chain_id": new_chain_id.strip(),
                        "parent_chain_id": None,
                        "generation": 1,
                        "year": date_gift.year,
                        "commitment_year": 1 if current_user.get("is_founding_devotee") else None,
                        "book": book_cat,
                        "donor": donor_name.strip(),
                        "donor_location": donor_loc.strip(),
                        "recipient": rec_name.strip(),
                        "recipient_location": rec_loc.strip(),
                        "recipient_contact": rec_contact.strip(),
                        "date_gifted": date_gift.strftime("%Y-%m-%d"),
                        "status": "Reading & Benefiting",
                        "next_recipients": [],
                        "notes": notes.strip()
                    }
                    if data_mgr.add_record(new_rec):
                        st.success(f"Successfully recorded distribution of {book_cat} to {rec_name}! Chain ID: {new_chain_id}")
                        st.rerun()
                    else:
                        st.error(f"Chain ID {new_chain_id} already exists. Please choose a unique Chain ID.")

    with tab_sponsor_two:
        st.markdown("#### 🌿 The 2-Book Chain Reaction")
        st.markdown("""
        When a recipient has read the book and voluntarily feels inspired and financially able to sponsor **two new books**, 
        enter their details below. The system will automatically create **two child distribution records** and link the family tree!
        """)

        records = data_mgr.load_all()
        eligible_parents = [r for r in records if "Completed" not in r.get("status", "")]
        parent_options = {f"{r['chain_id']} - {r['recipient']} (Gen {r.get('generation', 1)})": r for r in eligible_parents}

        if not parent_options:
            st.info("All current recipients have already completed their 2-book chains!")
        else:
            selected_parent_key = st.selectbox("Select Inspired Recipient who is sponsoring 2 books:", list(parent_options.keys()))
            parent_record = parent_options[selected_parent_key]

            st.info(f"**Parent Record**: {parent_record['recipient']} received {parent_record['book']} under `{parent_record['chain_id']}`.")

            with st.form("sponsor_two_books_form", clear_on_submit=True):
                st.markdown("##### 🎁 Recipient 1 Details (Child Branch A)")
                col_a1, col_a2 = st.columns(2)
                with col_a1:
                    r1_name = st.text_input("Recipient 1 Name:*")
                    r1_book = st.selectbox("Recipient 1 Book:", ["Bhagavad-gītā As It Is", "Śrīmad-Bhāgavatam (Canto 1)"], key="r1_b")
                with col_a2:
                    r1_city = st.text_input("Recipient 1 City:*", key="r1_c")
                    r1_notes = st.text_input("Recipient 1 Notes (Relation/Occasion):", key="r1_n")

                st.markdown("##### 🎁 Recipient 2 Details (Child Branch B)")
                col_b1, col_b2 = st.columns(2)
                with col_b1:
                    r2_name = st.text_input("Recipient 2 Name:*")
                    r2_book = st.selectbox("Recipient 2 Book:", ["Bhagavad-gītā As It Is", "Śrīmad-Bhāgavatam (Canto 1)"], key="r2_b")
                with col_b2:
                    r2_city = st.text_input("Recipient 2 City:*", key="r2_c")
                    r2_notes = st.text_input("Recipient 2 Notes (Relation/Occasion):", key="r2_n")

                confirm_voluntary = st.checkbox("I confirm that the recipient voluntarily chose to sponsor these 2 books without pressure.", value=True)
                submit_chain = st.form_submit_button("🌱 Create 2-Book Child Branches", use_container_width=True)

                if submit_chain:
                    if not r1_name.strip() or not r2_name.strip() or not r1_city.strip() or not r2_city.strip():
                        st.error("Please enter complete details for both recipients.")
                    elif not confirm_voluntary:
                        st.error("Sponsorship must be strictly voluntary.")
                    else:
                        ok = data_mgr.create_two_book_chain(
                            parent_chain_id=parent_record["chain_id"],
                            sponsor_name=parent_record["recipient"],
                            sponsor_location=parent_record.get("recipient_location", "Unknown"),
                            recipient_1={"name": r1_name.strip(), "book": r1_book, "location": r1_city.strip(), "notes": r1_notes.strip()},
                            recipient_2={"name": r2_name.strip(), "book": r2_book, "location": r2_city.strip(), "notes": r2_notes.strip()}
                        )
                        if ok:
                            st.success(f"Hare Krishna! Two new child branches created from {parent_record['recipient']}! Chain reaction propagated!")
                            st.rerun()
                        else:
                            st.error("Failed to propagate chain. Please check parent ID.")


# ==============================================================================
# MODULE 5: DIGITAL CHAIN TREE (Visual Network)
# ==============================================================================
elif menu == "🌳 Digital Chain Tree":
    st.markdown("### 🌳 Digital Chain Tree (Devotional Family Tree)")
    st.caption("Visualizing how one seed book blossoms into multiple generations of transcendental distribution.")

    tree_roots = data_mgr.build_network_tree()
    
    st.markdown(f"**Founding Chain Roots Recorded: {len(tree_roots)}**")

    for root in tree_roots:
        gen1_badge = f"<span class='badge-gen1'>Gen {root.get('generation', 1)} (Seed)</span>"
        status_color = "#2E7D32" if "Completed" in root.get("status", "") else "#E65100"
        
        with st.expander(f"🪷 **Chain `{root['chain_id']}`**: {root.get('donor')} ➔ **{root.get('recipient')}** ({root.get('recipient_location')})", expanded=True):
            st.markdown(f"""
            <div class='tree-card'>
                <div style='display: flex; justify-content: space-between; align-items: center;'>
                    <strong>{root.get('book')}</strong>
                    {gen1_badge}
                </div>
                <div style='font-size: 13px; color: #5D4037; margin-top: 6px;'>
                    👤 <strong>Original Sponsor</strong>: {root.get('donor')} ({root.get('donor_location')})<br>
                    🎁 <strong>Recipient</strong>: {root.get('recipient')} ({root.get('recipient_location')})<br>
                    📅 <strong>Date Gifted</strong>: {root.get('date_gifted')} | <strong>Status</strong>: <span style='color: {status_color}; font-weight: 700;'>{root.get('status')}</span>
                </div>
            </div>
            """, unsafe_allow_html=True)

            children = root.get("children", [])
            if children:
                st.markdown(f"**🌿 Child Sponsorships Generated ({len(children)} branches):**")
                for ch in children:
                    gen2_badge = f"<span class='badge-gen2'>Gen {ch.get('generation', 2)}</span>"
                    st.markdown(f"""
                    <div style='margin-left: 30px; border-left: 3px solid #81C784; padding-left: 14px; margin-bottom: 8px;'>
                        <strong>Branch `{ch['chain_id']}`</strong>: {ch.get('donor')} ➔ <strong>{ch.get('recipient')}</strong> ({ch.get('recipient_location')}) {gen2_badge}<br>
                        <span style='font-size: 12px; color: #555;'>📖 {ch.get('book')} | 📅 {ch.get('date_gifted')} | Status: {ch.get('status')}</span>
                    </div>
                    """, unsafe_allow_html=True)

                    grandchildren = ch.get("children", [])
                    if grandchildren:
                        for gch in grandchildren:
                            gen3_badge = f"<span class='badge-gen3'>Gen {gch.get('generation', 3)}</span>"
                            st.markdown(f"""
                            <div style='margin-left: 60px; border-left: 3px solid #64B5F6; padding-left: 14px; margin-bottom: 6px;'>
                                <strong>Sub-Branch `{gch['chain_id']}`</strong>: {gch.get('donor')} ➔ <strong>{gch.get('recipient')}</strong> ({gch.get('recipient_location')}) {gen3_badge}<br>
                                <span style='font-size: 11px; color: #666;'>📖 {gch.get('book')} | Status: {gch.get('status')}</span>
                            </div>
                            """, unsafe_allow_html=True)
            else:
                st.caption("🌱 No child branches yet. Currently in the reading and absorption phase.")


# ==============================================================================
# MODULE 6: GIFTING KIT & AI ASSISTANT
# ==============================================================================
elif menu == "💌 Gifting Kit & AI Assistant":
    st.markdown("### 💌 Devotional Outreach Kit & AI Chain Assistant")

    tab_msg, tab_ai, tab_followup, tab_nectar = st.tabs([
        "📱 Golden Gift Message Generator",
        "🤖 AI Chain Assistant",
        "🕊️ Respectful Follow-up Guide",
        "🪷 Prabhupāda Nectar Quotes"
    ])

    with tab_msg:
        st.markdown("#### 💌 Pre-formatted Gift Card & WhatsApp Message")
        st.caption("Generate a personalized, respectful message to accompany the book gift.")
        
        c1, c2 = st.columns(2)
        with c1:
            g_rec = st.text_input("Recipient Name:", value="Rajesh ji")
            g_book = st.selectbox("Gifted Book:", ["Bhagavad-gītā As It Is", "Śrīmad-Bhāgavatam"])
            g_donor = st.text_input("Your Name (Donor):", value=current_user["name"])
        with c2:
            occasion = st.text_input("Occasion (Optional):", value="Devotional Gift / New Year")

        formatted_msg = f"""Hare Krishna {g_rec}! 🙏

Please accept this copy of *{g_book}* as a humble gift from us to you and your family. 

There is absolutely no payment expected from you. This is completely free of cost.

"Please read it, understand its divine teachings and let Krishna enter your life through this knowledge. And someday, when you feel inspired and are financially comfortable to do so, please consider gifting another copy to someone else. Let the gift of devotion continue from one home to another."

Wishing you and your household peace, joy, and spiritual wisdom!

Warm regards,
{g_donor}
Book Seva Initiative | ISKCON / Hare Krishna Movement
"""
        st.text_area("Copyable WhatsApp / SMS Message:", value=formatted_msg, height=240)
        st.success("Tip: Copy the text above and send it directly via WhatsApp or print it as a card!")

    with tab_ai:
        st.markdown("#### 🤖 AI Natural Language Chain Assistant")
        st.caption("Ask questions about your book distribution chains, verified directly from current application records.")

        sample_prompts = [
            "How many books have been distributed this year?",
            "Which chains have completed their 2-book sponsorship?",
            "Show distribution summary across cities",
            "Which chains have pending follow-up?"
        ]
        chosen_prompt = st.selectbox("Sample Questions:", ["(Type custom question below)"] + sample_prompts)
        user_query = st.text_input("Ask a question:", value="" if chosen_prompt.startswith("(") else chosen_prompt)

        if st.button("Ask Assistant", use_container_width=True):
            if user_query.strip():
                ans = data_mgr.query_ai_insights(user_query)
                st.markdown(ans)
            else:
                st.warning("Please type a question.")

    with tab_followup:
        st.markdown("#### 🕊️ The Gentle, Zero-Pressure Follow-up Guide")
        st.markdown("""
        **Guiding Principle**:
        Śrīla Prabhupāda’s book distribution is based on spiritual love and voluntary service. 
        Under no circumstances should any recipient feel pressure, guilt, or embarrassment.

        **Recommended Timeline**:
        - **Month 1**: A simple warm check-in. *"Hope you are enjoying the initial chapters!"*
        - **Month 3**: Inquire if they have any questions on the philosophy or need reading recommendations.
        - **Month 6-12**: Share the vision of the 2-book chain reaction only if they express genuine joy and inspiration.
        """)

    with tab_nectar:
        st.markdown("#### 🪷 Śrīla Prabhupāda's Words on Transcendental Books")
        st.markdown("""
        > *"If you sell one book, that will remain. It will change someone's life. We are not selling books for money; we are selling books for their liberation."*
        > 
        > — **Śrīla Prabhupāda**, Letter to Hansadutta, 1971

        > *"These books are not ordinary books. They are the spoken words of the Supreme Personality of Godhead and His pure devotees. Anyone who reads them will be delivered."*
        > 
        > — **Śrīla Prabhupāda**, Room Conversation, Bombay, 1974
        """)


# ==============================================================================
# MODULE 7: DEVOTEE REGISTRATION & RBAC
# ==============================================================================
elif menu == "👤 Devotee Registration":
    st.markdown("### 👤 Devotee Registration & RBAC Onboarding")
    st.caption("Sign in with Google, accept the sacred mission, and receive your permanent Book Seva ID.")

    with st.form("registration_form"):
        st.markdown("#### 1. Personal & Google Account Details")
        c1, c2 = st.columns(2)
        with c1:
            reg_name = st.text_input("Full Name:*", placeholder="e.g. Radheshyam Das / Amit Sharma")
            reg_email = st.text_input("Google Email Address:*", placeholder="name@gmail.com")
            reg_mobile = st.text_input("Mobile Number (optional):", placeholder="+91 98765 43210")
        with c2:
            reg_city = st.text_input("City & State:*", placeholder="e.g. Visakhapatnam, AP")
            reg_temple = st.text_input("ISKCON Centre / Temple (optional):", placeholder="e.g. Hare Krishna Movement Vizag")
            reg_role = st.selectbox("Select Participation Role:*", [
                "Founding Devotee",
                "Chain Sponsor",
                "Book Recipient",
                "Seva Coordinator"
            ])

        st.markdown("#### 2. Sacred Mission & Guiding Principles Acceptance")
        st.markdown("""
        <div style="background: #FFF8E1; border: 1px solid #FFE082; padding: 12px 16px; border-radius: 8px; font-size: 13px;">
            <strong>By registering, I solemnly declare:</strong><br>
            • Every book gifted is 100% free of cost with zero obligation or payment expected.<br>
            • Recipients are encouraged to voluntarily sponsor 2 new books only when financially comfortable.<br>
            • No pressure, guilt, or compulsory deadlines will ever be imposed on any recipient.<br>
            • The ultimate vision is taking transcendental knowledge into every household.
        </div>
        """, unsafe_allow_html=True)
        accept_mission = st.checkbox("I accept the Sacred Mission, Guiding Principles, and Privacy Terms (v1.0-2026)*", value=False)

        submit_reg = st.form_submit_button("🌸 Complete Registration & Generate Book Seva ID", use_container_width=True)

        if submit_reg:
            if not reg_name.strip() or not reg_email.strip() or not reg_city.strip():
                st.error("Please fill in all mandatory fields marked with an asterisk (*).")
            elif not accept_mission:
                st.error("You must accept the sacred mission principles to register.")
            else:
                ok, msg, user_obj = auth_mgr.register_user(
                    name=reg_name,
                    email=reg_email,
                    mobile=reg_mobile,
                    city=reg_city,
                    temple=reg_temple,
                    role=reg_role,
                    mission_accepted=accept_mission
                )
                if ok and user_obj:
                    st.success(f"🎉 Hare Krishna! Registration successful! Your Book Seva ID is **{user_obj['book_seva_id']}**.")
                    st.session_state.current_user = user_obj
                    st.rerun()
                else:
                    st.error(msg)


# ==============================================================================
# MODULE 8: MOBILE APP (PWA) INSTALL GUIDE
# ==============================================================================
elif menu == "📱 Mobile App (PWA)":
    st.markdown("### 📱 Progressive Web App (PWA) Installation")
    st.caption("Book Seva is built mobile-first and can be installed directly onto your home screen without going through an app store.")

    pwa_helper.render_pwa_install_guide()

    st.markdown("---")
    st.markdown("#### 🌟 Why PWA for Book Seva?")
    st.markdown("""
    - **Instant Access**: Launches in fullscreen without browser bars like a native mobile app.
    - **No App Store Hassle**: Devotees and recipients do not need to download large APKs or search app stores.
    - **Universal Compatibility**: Works identically on Android, iPhones, iPads, Mac, and Windows.
    - **Fast & Lightweight**: Consumes minimal battery and data, ideal for field book distribution.
    """)

    st.markdown("#### 🛠️ Deployment on Streamlit Community Cloud")
    st.markdown("""
    To host this application for all 15 founding devotees and global participants:
    1. Push this repository to **GitHub** (e.g. `your-username/book-seva-pwa`).
    2. Go to [share.streamlit.io](https://share.streamlit.io).
    3. Click **"Create app"** &rarr; Select your GitHub repository &rarr; Set main file to `app.py`.
    4. Click **Deploy!** Your app will be live with free global HTTPS hosting.
    """)
