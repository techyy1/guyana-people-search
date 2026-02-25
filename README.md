# 🕵️ Guyana People Search

[![Python Version](https://img.shields.io/badge/python-3.8%2B-blue)](https://www.python.org/)
[![License](https://img.shields.io/badge/license-MIT-green)](LICENSE)
[![GitHub stars](https://img.shields.io/github/stars/techyy1/guyana-people-search)](https://github.com/techyy1/guyana-people-search/stargazers)
[![GitHub issues](https://img.shields.io/github/issues/techyy1/guyana-people-search)](https://github.com/techyy1/guyana-people-search/issues)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen)](https://github.com/techyy1/guyana-people-search/pulls)

A comprehensive **Open Source Intelligence (OSINT)** toolkit for investigating people and property in Guyana. Built with ❤️ by [techyy1](https://github.com/techyy1) & DARYL.

🌐 **Live Demo**: Coming Soon  
📦 **Version**: 2.0.0  
🏠 **Built in**: Guyana  

---

## ✨ Features at a Glance

| Module | Description | Status |
|--------|-------------|--------|
| 👤 **Person Search** | Find usernames, social media profiles, news mentions | ✅ Stable |
| 🏠 **Property Search** | Check deeds, tax records, gazette notices | ✅ Stable |
| 🔐 **Collateral Registry** | See if property was used as loan collateral | ✅ Stable |
| ⚖️ **Court Records** | Search E-Litigation Portal for cases | 🚧 Beta |
| 📱 **Telecom Search** | Identify phone providers, format numbers | ✅ Stable |
| 🗳️ **Voter Registration** | Verify GECOM registration status | 🚧 Beta |
| 📰 **News Search** | Search Guyana news sources | 🚧 Beta |
| 🔍 **Stolen Property Tracker** | Track stolen items across all databases | ✅ Stable |

---

## 🚀 Quick Start

### Option 1: CLI Tool (Terminal)
```bash
# Clone the repository
git clone https://github.com/techyy1/guyana-people-search.git
cd guyana-people-search

# Set up Python environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run the unified menu
python backend/menu.py

Option 2: Web Interface (Beautiful UI)

# After installing dependencies, run:
cd web_app
python app.py

# Open your browser to:
http://localhost:5000

📋 Usage Examples
🔍 Person Search

python backend/enhanced_main.py person "John Doe"

🏠 Property Search

python backend/enhanced_main.py property "123 Main Street, Georgetown"

📱 Telecom Number Lookup

python backend/telecom_search.py number "+5926001234"

🔍 Stolen Property Tracker

python backend/stolen_property_tracker.py "Blue Toyota Hilux" "Owner Name" "2023-06-15"

🎯 Unified Menu (Easiest!)

python backend/menu.py

🖥️ Screenshots

┌─────────────────────────────────────────────────────────────┐
│  🕵️ Guyana People Search                                    │
│  ═════════════════════════════════════════════════════════  │
│                                                             │
│  MAIN MENU                                                  │
│  1. 👤 Person Search                                        │
│  2. 🏠 Property Search                                      │
│  3. 🔐 Collateral Registry                                  │
│  4. 📱 Telecom Search                                       │
│  5. 🔍 Stolen Property Tracker                              │
│  6. 📊 Module Status                                        │
│  7. 🚪 Exit                                                  │
│                                                             │
└─────────────────────────────────────────────────────────────┘

🛠️ Module Details
1. 👤 Person Search (enhanced_main.py)

    Generates username variations from names

    Searches social media platforms

    Checks voter registration status

    Searches news mentions

2. 🏠 Property Search (property_tracker.py, tax_checker.py)

    Deeds registry lookup

    GRA property tax verification

    Official Gazette monitoring

3. 🔐 Collateral Registry (collateral_search.py)

    Search by debtor name

    Search by collateral description

    Search by lender/secured party

    Critical for stolen property investigations

4. 📱 Telecom Search (telecom_search.py)

    Identify provider from phone number

    Format Guyana numbers correctly

    USSD codes for balance checks

    Store locations for Digicel

5. 🔍 Stolen Property Tracker (stolen_property_tracker.py)

    Based on real experience

    Tracks property across all databases

    Statute of limitations calculator

    Generates comprehensive reports

6. ⚖️ Court Records (court_search.py)

    E-Litigation Portal search

    Land Court cases

    Property disputes

7. 🗳️ Voter Registration (voter_search.py)

    GECOM registration verification

    Deceased person check

    Voter statistics

8. 📰 News Search (news_search.py)

    Stabroek News (archives)

    Kaieteur News

    Guyana Chronicle

📊 Module Status

{
    "Person Search": "✅ Stable",
    "Property Search": "✅ Stable", 
    "Collateral Registry": "✅ Stable",
    "Telecom Search": "✅ Stable",
    "Stolen Property Tracker": "✅ Stable",
    "Court Records": "🚧 Beta",
    "Voter Registration": "🚧 Beta", 
    "News Search": "🚧 Beta"
}

🎯 Why This Tool?
🇬🇾 For Guyana, By Guyanese

Built specifically for Guyanese data sources and needs.
🔒 Privacy Focused

    No personal data collected

    All searches are local

    No tracking, no analytics

📚 Educational

Learn how OSINT works while finding information.
💪 Based on Real Experience

The stolen property tracker comes from personal experience - this tool exists because someone needed it.
🚦 Roadmap
Phase 1: CLI Foundation ✅

    ✅ Basic search modules

    ✅ Unified menu system

    ✅ Results saving

Phase 2: Enhanced Modules ✅

    ✅ Telecom search

    ✅ Stolen property tracker

    ✅ Collateral registry

Phase 3: Web Interface 🚧 (In Progress)

    🚧 Flask web app

    🚧 Beautiful CSS design

    🚧 Interactive graphs

    🚧 Mobile responsive

Phase 4: Production 🎯 (Coming Soon)

    ⬜ Live demo server

    ⬜ User accounts

    ⬜ Saved searches

    ⬜ Email alerts

🤝 Contributing

We welcome contributions! Here's how you can help:

    Add new data sources - Know a Guyanese database we missed?

    Improve existing modules - Better scraping, more features

    Fix bugs - Found an issue? Submit a PR!

    Documentation - Help make the docs better

    Share - Tell others about the tool

Development Setup

git clone https://github.com/techyy1/guyana-people-search.git
cd guyana-people-search
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
# Make your changes
# Submit a pull request!

⚠️ Legal & Ethical Use

This tool is designed for legal and ethical investigations only. Users are responsible for complying with all applicable laws, including:

    Privacy laws in Guyana

    Data protection regulations

    Terms of service of searched websites

Do not use for:

    Harassment or stalking

    Identity theft

    Unauthorized access

    Any illegal activity

The creators (techyy1 & DARYL) are not responsible for misuse.
📄 License

MIT License - See LICENSE file for details.
🙏 Acknowledgments

    Guyana Times, Stabroek News, Kaieteur News, Guyana Chronicle - News sources

    E-Litigation Portal - Judiciary of Guyana

    GECOM - Guyana Elections Commission

    Deeds and Commercial Registries Authority - Property records

    One Communications & Digicel - Telecom information

    The Guyana community - For inspiration and support

    Ray's personal experience - The stolen property tracker exists because of you

📞 Contact & Support

    GitHub: @techyy1

    Issues: Report a bug

    Discussions: Join the conversation

⭐ Support the Project

If you find this tool useful:

    ⭐ Star the repository

    🐦 Share on social media

    👥 Tell other Guyanese developers

    🤝 Contribute code or ideas

Built in Guyana, with love and circuits. 🇬🇾❤️🤖

*From C64 to OSINT - 52 years of hacking wisdom.*
