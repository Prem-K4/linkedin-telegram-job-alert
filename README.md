# linkedin-telegram-job-alert

# 🚨 Automated LinkedIn Job Alert Bot (Telegram)

An automated, serverless job-tracking pipeline built with **Python** and **GitHub Actions** that continuously monitors LinkedIn job postings for **AI Safety, Red Teaming, RLHF/SFT, and Tamil/Indic Language Team Lead** roles and delivers instant notifications via Telegram.

## 🎯 Target Roles Monitored
- **Leadership & Localization:** Tamil Team Lead, Tamil Language Lead, Indic Language Lead, I18N Project Lead (Tamil), AI Trainer Team Lead
- **AI Safety & Evaluation:** AI Safety Red Teamer, Red Teaming Lead, Adversarial Prompt Expert, RLHF & SFT Specialists

## ⚙️ How It Works
1. **Feed Ingestion:** Parses real-time RSS feeds filtered for target LinkedIn job postings.
2. **Deduplication:** Tracks previously alerted job IDs in `seen_jobs.txt` to ensure zero duplicate notifications.
3. **Serverless Scheduling:** Runs automatically every 30 minutes via **GitHub Actions** without requiring external hosting.
4. **Instant Delivery:** Pushes formatted job alerts directly to Telegram using the Telegram Bot API.

## 🛠️ Tech Stack
- **Language:** Python 3.11 (`feedparser`, `requests`)
- **Automation:** GitHub Actions (Cron Scheduler)
- **Notification:** Telegram Bot API

---
*Built by [Prem Kumar](https://www.linkedin.com/in/prem-kumar-72a8a197/)
