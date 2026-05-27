# Technical Documentation: AI M-Pesa Financial Assistant

## 1. Project Overview

The AI M-Pesa Financial Assistant is a lightweight, mobile-responsive web application designed to help Kenyan users identify spending leaks, track micro-transactions, and analyze mobile loan fees (Fuliza/M-Shwari).

---

## 2. Problem Statement

| # | Problem | Description |
|---|---|---|
| 1 | **Financial Blindness** | Most Kenyans live on M-Pesa but struggle to track their money due to hundreds of fragmented micro-payments (e.g., Boda Boda, airtime, snacks). |
| 2 | **The "Melting Money" Effect** | Users feel intense anxiety when their M-Pesa balances hit zero, without knowing exactly where their cash vanished. |
| 3 | **Hidden Mobile Loan Traps** | High accumulation of hidden transaction charges, interest fees, and penalties from services like Fuliza, M-Shwari, and KCB M-Pesa go unnoticed. |
| 4 | **Mixed Hustle Finances** | Small-scale online vendors and side-hustlers mix personal expenses with business revenues on a single personal M-Pesa line, making profit tracking nearly impossible. |
| 5 | **Tedious Manual Tracking** | Reading through dozens of pages of a complex Safaricom PDF statement or copying text messages into an Excel spreadsheet is exhausting and confusing for the average person. |
| 6 | **Lack of Localized Tools** | Existing financial apps are built for Western bank accounts and credit cards, rendering them completely useless for the unique structure of the Kenyan M-Pesa ecosystem. |

---

## 3. Objectives & Solution

| # | Goal | Description |
|---|---|---|
| 1 | **Launch a Live Product** | Build and deploy a secure, mobile-friendly web application within 3 months. |
| 2 | **Automate Revenue Collection** | Integrate a local payment gateway to collect KES 300 automatically per statement audit via M-Pesa STK Push. |
| 3 | **Deliver Instant Insights** | Convert a messy Safaricom PDF statement into interactive visual charts in under 5 seconds using AI. |
| 4 | **Expose Money Leaks** | Explicitly isolate and highlight hidden fees, Fuliza interest charges, and heavy lifestyle spending for the user. |
| 5 | **Guarantee 100% Privacy** | Ensure zero permanent data storage by processing statements strictly in temporary server memory (RAM). |
| 6 | **Achieve Market Fit** | Target Kenyan digital professionals and side-hustlers via TikTok and X (Twitter) to acquire the first 100 paying users. |

---

## 4. Competitive Edge

While similar tools exist, they leave a massive gap open for this product strategy. Market share can be won through three specific differentiators:

| # | Differentiator | Why It Wins |
|---|---|---|
| 1 | **LLM Chatbot Advantage — "Ask Your Statement"** | Most competitors only produce rigid pie charts. Because the backend leverages the OpenAI API, users can ask natural questions like *"How much did I send to my mom last month?"* or *"Give me an action plan to cut my Fuliza interest bills by half next month."* No competing local tool offers this. |
| 2 | **No App Installation Required** | Building a native Android or iOS app forces users through the Play Store, storage checks, and downloads. The FastAPI + HTML setup works instantly through a mobile browser link shared directly on TikTok or X. |
| 3 | **Absolute Zero Storage Compliance** | Competitors like MyStatement require an email address to deliver the PDF report. By rendering the visual dashboard directly on-screen inside temporary RAM and destroying the context immediately after, this product offers a stronger and more trustworthy privacy architecture. |

---

## 5. Technical Stack

| Layer | Technology | Reason for Choice |
|---|---|---|
| Frontend UI | HTML5, Tailwind CSS | Lightning-fast page loads; fully responsive on mobile screens. |
| Visualizations | Chart.js (CDN) | Lightweight client-side library; creates interactive pie/doughnut charts without complex JS frameworks. |
| Backend API | Python 3.11+, FastAPI | Extremely fast execution; native asynchronous support; automatic OpenAPI documentation. |
| PDF Extraction | pypdf | Reads digital text streams straight out of cryptographic Safaricom documents locally. |
| AI Processor | OpenAI API (gpt-4o-mini) | Highly cost-efficient ($0.15 per million input tokens); supports strict JSON Structured Outputs. |
| Payment Gateway | IntaSend or Chapa API | Simple local Python wrappers for Safaricom Daraja; handles STK push and webhook callbacks natively. |
| Deployment Platform | GitHub + Railway.app | Automated deployment pipelines from code repository directly to a public production URL. |

---

## 6. Data Dictionary & System Payloads

### 6.1 Database User State Schema

A single lightweight user table tracks payment flags within an active session:

```json
{
  "user_id": "usr_9481023",
  "email": "user@domain.ke",
  "has_paid": true,
  "payment_tracking_id": "txn_849201948",
  "created_at": "2026-05-27T15:49:00Z"
}
```

### 6.2 OpenAI API Structured JSON Format

The FastAPI backend enforces strict structural consistency by demanding that OpenAI return data matching this layout exactly:

```json
{
  "categories": [
    { "name": "Food & Groceries",          "total_kes": 12450 },
    { "name": "Rent & Bills",              "total_kes": 25000 },
    { "name": "Airtime & Internet",        "total_kes": 3200  },
    { "name": "Transport & Boda",          "total_kes": 4800  },
    { "name": "Mobile Loan Fees & Fuliza", "total_kes": 1850  },
    { "name": "Sent to Individuals",       "total_kes": 14200 },
    { "name": "Received Money",            "total_kes": 65000 }
  ],
  "total_spent_kes": 61500,
  "financial_leak_insight": "You spent KES 1,850 on mobile loan interest charges this month. Clearing your daily outstanding balances early will prevent your money from leaking to automated transaction fees."
}
```

---

## 7. Security & Compliance Protocol

Because financial privacy is the biggest bottleneck to user adoption in Kenya, the system implements **Zero-Footprint Data Processing**:

- **Volatile RAM Ingestion** — Uploaded files are converted into an in-memory binary stream using `io.BytesIO`. No `upload/` folder is ever created on the cloud host disk.
- **Context Discarding** — As soon as the raw text payload string is passed into the OpenAI HTTPS tunnel, the Python data objects inside the application context are explicitly garbage collected.
- **Data Retention Policy** — The application database stores zero transaction histories, descriptions, names, or individual tracking logs. It only retains a receipt number indicating the KES 300 purchase was fulfilled.

---

## 8. The 3-Month Implementation Milestones

### Month 1: Local Engineering MVP

- Set up local development environment files (`main.py`, `index.html`, `requirements.txt`).
- Write and refine the system instruction prompt to handle edge cases like failed or reversed transactions inside the statement.
- Inject Chart.js to map static mock JSON payloads into beautiful user-facing dashboard visuals.

### Month 2: Paywall and Webhooks Integration

- Register for an active developer account on IntaSend or Chapa to get API credentials for the testing sandbox.
- Add an asymmetric endpoint (`@app.post("/webhook")`) inside FastAPI to listen for secure, automated payment confirmation callbacks from the gateway provider.
- Run end-to-end integration tests ensuring a file upload module only appears after the gateway marks the session status flag as complete.

### Month 3: Cloud Deployment & Market Launch

- Establish a public code repository on GitHub and connect it to a production host like Railway.app or Render.com.
- Execute live payment verification using a real production Till/Paybill channel.
- Launch organic visual marketing campaigns across local video-first distribution networks (TikTok and X/Twitter) targeting Kenyan digital side-hustlers and young professionals.

---

## 9. PDF Decryption Protocol

### 9.1 The Problem

Every official M-Pesa PDF statement delivered to a user's email is **password-encrypted by Safaricom**. The password is always one of the following, depending on account type:

| Account Type | PDF Password |
|---|---|
| Personal M-Pesa | National ID Number |
| Passport Holder | Passport Number |
| Business / Paybill | Organization Registration Number |

Passing an encrypted PDF directly into `pypdf` or the OpenAI API without decryption will crash the server with:

```
PdfReadError: File has not been decrypted
```

### 9.2 The Fix — In-Memory Decryption Flow

The decryption must happen **entirely in RAM** before any text extraction occurs. No decrypted file is ever written to disk.

**Step-by-step flow:**

```
User uploads PDF + enters ID/Password
        ↓
FastAPI receives both as multipart form data
        ↓
PDF bytes loaded into io.BytesIO (RAM only)
        ↓
pypdf attempts reader.decrypt(password)
        ↓
If decrypt returns 0 → return HTTP 400 "Wrong password"
If decrypt returns 1 or 2 → proceed to text extraction
        ↓
Raw text passed to OpenAI API
        ↓
BytesIO object garbage collected — nothing persists
```

### 9.3 Frontend Change — Password Input Field

The upload form in `index.html` must include a password field alongside the file picker:

```html
<!-- PDF Upload -->
<input type="file" name="pdf_file" accept=".pdf" required />

<!-- Decryption Password (National ID / Passport / Reg Number) -->
<input
  type="password"
  name="pdf_password"
  placeholder="Enter your ID / Passport / Reg Number"
  required
/>
```

> The `type="password"` attribute masks the input on screen and prevents the value from being stored in browser autofill history.

### 9.4 Backend Change — pypdf Decrypt Call

```python
import io
import pypdf

async def extract_pdf_text(file_bytes: bytes, password: str) -> str:
    stream = io.BytesIO(file_bytes)
    reader = pypdf.PdfReader(stream)

    if reader.is_encrypted:
        result = reader.decrypt(password)
        if result == 0:
            raise ValueError("Incorrect PDF password. Please use your National ID, Passport, or Registration Number.")

    text = ""
    for page in reader.pages:
        text += page.extract_text() or ""

    return text
```

### 9.5 Security Note

The password (National ID number) is transmitted over HTTPS, used once to call `reader.decrypt()` in memory, and **never logged, stored, or forwarded** to any third-party service including OpenAI. Only the extracted plain text is sent to the AI processor.

---

## 10. AI Prompt Engineering & Edge Case Handling

To prevent financial hallucinations, the OpenAI API must follow strict parsing rules designed for the standard text layout of a Safaricom M-Pesa PDF.

### 10.1 The Master System Instruction Prompt

```text
You are a specialized Kenyan Financial Data Parser. Your sole job is to read raw 
text lines extracted from an official Safaricom M-Pesa statement and convert them 
into structured financial insights.

CRITICAL CALCULATION RULES:
1. Only look at Completed transactions. Ignore rows marked as "Failed", 
   "Cancelled", or "Declined".
2. If a transaction was "Reversed", subtract that specific amount from the 
   respective category total so the final math remains accurate.
3. Look out for "Fuliza" or "M-Shwari" automated deductions. Group these strictly 
   under "Mobile Loan Fees & Fuliza".
4. "Paybill" and "Buy Goods" transactions must be categorized by context 
   (e.g., KPLC/Zuku goes to 'Rent & Bills', Supermarkets go to 
   'Food & Groceries', Naivas/Carrefour go to 'Food & Groceries').
5. Transactions showing money sent to individual phone numbers or personal names 
   must go to 'Sent to Individuals'.

OUTPUT RULE: You must output ONLY a valid JSON object. Do not include any 
conversational text, markdown formatting blocks (like ```json), or explanations 
outside the JSON structure.
```

### 10.2 Edge Cases and Exception Matrix

| # | M-Pesa Edge Case | AI Handling Protocol |
|---|---|---|
| 1 | **Fuliza Automatic Grabs** | When a user receives money, Fuliza instantly deducts the owed balance in a hidden row. The AI must isolate this deduction and flag it as a fee, not an everyday spending expense. |
| 2 | **Merchant Name Masking** | Many business paybills display a parent company name instead of the consumer brand (e.g., "Pesapal" instead of the actual restaurant). The AI must use contextual clues to place it in the closest logical category. |
| 3 | **Airtime via Bank vs. M-Pesa** | Buying airtime directly via a bank paybill looks different from standard M-Pesa airtime messages. The AI must scan for keywords like "Airtime", "Safaricom", or "Telkom" across all transaction descriptions. |

---

## 11. Project Structure

```
mpesa-ai-assistant/
│
├── 📄 main.py                        # FastAPI app entry point — all routes live here
├── 📄 requirements.txt               # Pinned Python dependencies
├── 📄 .env                           # Secret keys (OpenAI, IntaSend/Chapa) — never committed
├── 📄 .env.example                   # Safe template showing required env variable names
├── 📄 .gitignore                     # Excludes .env, __pycache__, venv/
├── 📄 Procfile                       # Railway.app / Render.com process start command
├── 📄 README.md                      # Public-facing setup and usage guide
│
├── 📁 app/                           # Core application logic (importable modules)
│   ├── 📄 __init__.py
│   ├── 📄 pdf_parser.py              # pypdf in-memory decrypt + text extraction
│   ├── 📄 ai_processor.py            # OpenAI API call + structured JSON enforcement
│   ├── 📄 payment.py                 # IntaSend / Chapa STK Push + webhook handler
│   └── 📄 models.py                  # Pydantic schemas (UserSession, AnalysisResult)
│
├── 📁 frontend/                      # All user-facing HTML pages
│   ├── 📄 index.html                 # Landing page — pay KES 300 via M-Pesa STK Push
│   ├── 📄 upload.html                # PDF upload form (shown only after payment confirmed)
│   └── 📄 dashboard.html             # Results page — Chart.js visuals + AI insights + chat
│
├── 📁 static/                        # Static assets served by FastAPI
│   ├── 📁 css/
│   │   └── 📄 style.css              # Custom Tailwind overrides and mobile tweaks
│   └── 📁 js/
│       ├── 📄 charts.js              # Chart.js doughnut/pie rendering logic
│       ├── 📄 upload.js              # File + password form submission handler
│       └── 📄 chat.js                # "Ask your statement" chatbox logic
│
├── 📁 tests/                         # Automated test suite
│   ├── 📄 test_pdf_parser.py         # Unit tests for decrypt + extraction edge cases
│   ├── 📄 test_ai_processor.py       # Mock OpenAI responses + JSON validation tests
│   └── 📄 test_payment.py            # Webhook callback simulation tests
│
└── 📁 docs/                          # Project documentation
    └── 📄 BLUEPRINT.md               # This master technical document
```

### 11.1 File Responsibilities at a Glance

| File | Responsibility |
|---|---|
| `main.py` | Registers all FastAPI routes: `GET /`, `POST /pay`, `POST /webhook`, `POST /analyze`, `POST /chat` |
| `app/pdf_parser.py` | Receives raw bytes + password → decrypts in RAM → returns plain text string |
| `app/ai_processor.py` | Sends extracted text to OpenAI with the master system prompt → validates and returns structured JSON |
| `app/payment.py` | Triggers M-Pesa STK Push → listens for gateway webhook → flips `has_paid` flag in session |
| `app/models.py` | Pydantic models that enforce request/response shapes across all endpoints |
| `frontend/index.html` | First screen — phone number input + KES 300 payment trigger |
| `frontend/upload.html` | Gated screen — PDF file picker + National ID password field |
| `frontend/dashboard.html` | Results screen — spending chart, leak insight card, AI chat interface |
| `static/js/charts.js` | Reads the JSON response and renders Chart.js doughnut visualization |
| `static/js/chat.js` | Sends follow-up questions to `/chat` endpoint and streams AI replies |
| `.env` | Stores `OPENAI_API_KEY`, `INTASEND_API_KEY`, `CHAPA_SECRET_KEY` — never pushed to GitHub |
| `Procfile` | Contains `web: uvicorn main:app --host 0.0.0.0 --port $PORT` for cloud deployment |

### 11.2 Request Flow Diagram

```
[User on Mobile Browser]
        │
        ▼
[index.html] → enters phone number → POST /pay
        │
        ▼
[app/payment.py] → triggers M-Pesa STK Push via IntaSend/Chapa
        │
        ▼
[M-Pesa] → user approves KES 300 on phone
        │
        ▼
[POST /webhook] → gateway confirms payment → session has_paid = true
        │
        ▼
[upload.html] → user uploads PDF + enters National ID password
        │
        ▼
[POST /analyze]
    ├── app/pdf_parser.py  → decrypt in RAM → extract text
    ├── app/ai_processor.py → send text to OpenAI → receive structured JSON
        │
        ▼
[dashboard.html] → Chart.js renders spending chart + leak insight displayed
        │
        ▼
[chat.js] → user asks follow-up question → POST /chat → OpenAI reply streamed back
```
