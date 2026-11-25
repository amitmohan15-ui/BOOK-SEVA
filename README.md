# 🪷 Book Seva – One Book, Two New Gifts, An Endless Chain
### *Taking Śrīla Prabhupāda’s Mission to Every Home*

A mobile-first **Progressive Web App (PWA)** built with **Streamlit** to track, celebrate, and compound devotional book distribution for Śrīla Prabhupāda's transcendental literature (*Bhagavad-gītā As It Is* and *Śrīmad-Bhāgavatam*).

Inspired by: **ISKCON Gambheeram Visakhapatnam | Hare Krishna Movement Vizag**

---

## 🌟 The Sacred Vision & 10-Year Commitment

> *"One of the greatest pleasures of Śrīla Prabhupāda was the distribution of transcendental literature... Every home a place of Krishna consciousness. Every book a seed of devotion. Every recipient a future distributor of transcendental knowledge."*

- **The Core Pledge**: **15 Founding Devotees** each commit to sponsoring **1 transcendental book annually for 10 years** (15 annual guaranteed seeds = 150 total seeds).
- **The Sacred Principle**: Every recipient receives their book **100% free of cost**. No payment, pressure, or guilt.
- **The 2-Book Chain Reaction**: Recipients are encouraged (voluntary, strictly according to financial comfort) to sponsor **two new books** when inspired, passing on the gift of devotion.

---

## 🎯 The 10-Year Benchmark: 30,540 Books

When all 15 founding devotees fulfill their annual 1-book pledge, and each inspired recipient voluntarily sponsors 2 books in the following year, the distribution compounds exponentially:

| Year | Founding Devotee Seeds | Chain-Generated Books (2-Book Multiplier) | New Books That Year | Cumulative Books Distributed | Multiplier |
|:---:|:---:|:---:|:---:|:---:|:---:|
| **1** | 15 | 0 | 15 | **15** | 1.0x |
| **2** | 15 | 30 | 45 | **60** | 2.0x |
| **3** | 15 | 90 | 105 | **165** | 3.7x |
| **4** | 15 | 210 | 225 | **390** | 6.5x |
| **5** | 15 | 450 | 465 | **855** | 11.4x |
| **6** | 15 | 930 | 945 | **1,800** | 20.0x |
| **7** | 15 | 1,890 | 1,905 | **3,705** | 35.3x |
| **8** | 15 | 3,810 | 3,825 | **7,530** | 62.8x |
| **9** | 15 | 7,650 | 7,665 | **15,195** | 112.6x |
| **10** | 15 | 15,330 | 15,345 | **30,540** | **203.6x** |

*The application calculates actual live performance side-by-side with dynamic simulation models (customizable conversion rates: 15% to 100%).*

---

## 🚀 Key Modules & Features

1. **🌟 Mission & Sacred Flow**: Visual process flow, guiding principles, and guided reading sequence for Prabhupāda's books.
2. **📊 Seva Dashboards**:
   - **Individual Dashboard**: Personal books gifted, recipients reached, and child branches active.
   - **Central Admin Dashboard**: City-wise spread, generation depth breakdown, and live conversion rate.
3. **📈 Compounding Calculator**: Interactive simulation sliders for founding devotees, pledge duration, voluntary rate %, and books per onward sponsor with Altair area/bar charts.
4. **📖 Distribution Register (Living Tracker)**:
   - Record direct book giftings (`Gen 1`).
   - **2-Book Chain Reaction Form**: Automatically generates child distribution records (`Child A` and `Child B`), updates parent status to *Completed*, and links family trees.
   - Filter by year, donor, city, and status with one-click **CSV export**.
5. **🌳 Digital Chain Tree**: Hierarchical family tree visualizing 1 → 2 → 4 → 8 book propagation with generation badges.
6. **💌 Devotional Outreach Kit & AI Assistant**:
   - Pre-formatted WhatsApp / SMS message generator with recipient name and book title.
   - Natural language AI assistant answering questions directly from verified register data.
   - Gentle, zero-pressure follow-up guide.
7. **👤 Devotee Registration & RBAC**:
   - Google Sign-in onboarding flow.
   - Role-Based Access Control: *Founding Devotee*, *Chain Sponsor*, *Book Recipient*, *Seva Coordinator*, *Administrator*.
   - Generates permanent Book Seva IDs (e.g. `BS-U-000001`, `BS-U-000015`).
   - Mandatory version-controlled sacred mission acceptance.
8. **📱 Progressive Web App (PWA)**:
   - Web App Manifest (`manifest.json`) and Service Worker (`sw.js`).
   - Standalone mobile fullscreen experience with offline caching.

---

## 💻 Local Quickstart

### Prerequisites
- Python 3.9+
- pip

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Run the Streamlit Application
```bash
streamlit run app.py
```
Open your browser at `http://localhost:8501`.

### 3. Run Unit Tests
```bash
python test_app.py
```

---

## ☁️ Deploying to GitHub & Streamlit Community Cloud

### Step 1: Push to GitHub
1. Create a new GitHub repository (e.g. `book-seva-pwa`):
   ```bash
   git init
   git add .
   git commit -m "Initial commit: Book Seva PWA"
   git branch -M main
   git remote add origin https://github.com/<YOUR-GITHUB-USERNAME>/book-seva-pwa.git
   git push -u origin main
   ```

### Step 2: Deploy on Streamlit Community Cloud (Free)
1. Go to **[share.streamlit.io](https://share.streamlit.io/)** and sign in with your GitHub account.
2. Click **"New app"**.
3. Select your repository: `<YOUR-GITHUB-USERNAME>/book-seva-pwa`.
4. Branch: `main`.
5. Main file path: `app.py`.
6. Click **"Deploy!"**.

Your application will be live globally on an HTTPS URL (e.g. `https://book-seva.streamlit.app/`).

---

## 📱 Installing on Mobile Devices (PWA)

Book Seva is designed mobile-first and can be installed directly to home screens without an app store:

### 🤖 Android (Chrome)
1. Open the deployed URL in Google Chrome on your mobile phone.
2. Tap the three dots menu (**⋮**) in the upper right.
3. Tap **"Install app"** or **"Add to Home screen"**.
4. The Book Seva lotus icon appears on your home screen and opens in fullscreen.

### 🍏 iPhone / iPad (Safari)
1. Open the deployed URL in Safari.
2. Tap the **Share** button (box with upward arrow **⬆**).
3. Scroll down and tap **"Add to Home Screen"**.
4. Tap **"Add"** in the top right corner.

---

## 📂 Project Structure

```
25.112026_BookDistribution/
├── .streamlit/
│   └── config.toml          # Devotional theme configuration (Saffron & Gold)
├── app.py                   # Main Streamlit PWA application
├── simulation.py            # Compounding engine, scenarios & 30,540 benchmark
├── data_manager.py          # Book distribution register, 2-book chain CRUD, tree builder & AI queries
├── auth_manager.py          # User registration, Google login simulation, permanent IDs & RBAC
├── pwa_helper.py            # PWA manifest, service worker injector & mobile guidance
├── manifest.json            # PWA Web App Manifest
├── sw.js                    # PWA Service Worker for offline caching
├── test_app.py              # Unit tests for simulation, register, and auth
├── requirements.txt         # Production dependencies
├── .gitignore               # Git ignore rules
└── README.md                # Documentation & deployment guide
```

---

## 🙏 Dedication

> *This application is humbly offered at the lotus feet of His Divine Grace A.C. Bhaktivedanta Swami Śrīla Prabhupāda.*
>
> **Hare Krishna Hare Krishna Krishna Krishna Hare Hare**  
> **Hare Rama Hare Rama Rama Rama Hare Hare**
