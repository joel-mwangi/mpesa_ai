# ai_processor.py — OpenAI API integration with strict JSON output enforcement

import os
import json
from openai import AsyncOpenAI
from app.models import AnalysisResult

client = AsyncOpenAI(api_key=os.getenv("OPENAI_API_KEY"))

SYSTEM_PROMPT = """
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
   (e.g., KPLC/Zuku goes to 'Rent & Bills', Naivas/Carrefour go to
   'Food & Groceries').
5. Transactions showing money sent to individual phone numbers or personal names
   must go to 'Sent to Individuals'.

OUTPUT RULE: You must output ONLY a valid JSON object. Do not include any
conversational text, markdown formatting blocks, or explanations outside the
JSON structure.
"""


async def analyze_statement(raw_text: str) -> AnalysisResult:
    """
    Sends extracted PDF text to OpenAI gpt-4o-mini and returns a validated
    AnalysisResult object. Raw text is discarded after the API call.
    """
    response = await client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": raw_text},
        ],
        temperature=0,
    )

    raw_json = response.choices[0].message.content

    # Discard raw text from memory
    del raw_text

    parsed = json.loads(raw_json)
    return AnalysisResult(**parsed)


async def chat_with_statement(question: str, statement_context: str) -> str:
    """
    Handles follow-up questions from the dashboard chat interface.
    Uses the statement text as context without re-uploading the PDF.
    """
    response = await client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": f"Statement data:\n{statement_context}"},
            {"role": "user", "content": question},
        ],
        temperature=0.3,
    )

    return response.choices[0].message.content
