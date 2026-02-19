---
name: doc-to-socials
description: Create X (Twitter) and LinkedIn drafts in Typefully from an uploaded document (.pdf, .docx, .txt, .md) or a provided doc URL. Use when the user wants to upload a document and get social posts drafted, cross-posted, or scheduled for X and LinkedIn via Typefully.
---

# Instructions
Follow these steps exactly when this skill is triggered.

## 1) Collect the source document
- Ask the user to upload a document or provide a local path.
- If they provide a public URL, download it with `curl -L -o <file>` and confirm the saved path.
- If the document is large or sensitive, confirm what sections to summarize before drafting posts.

## 2) Extract plain text
- For `.txt` or `.md`, read the file directly.
- For `.pdf` or `.docx`, use `scripts/extract_text.py`:
```bash
python3 {baseDir}/scripts/extract_text.py /path/to/file.docx > /tmp/doc.txt
```
- If extraction fails due to missing dependencies, ask the user for a plaintext export.

## 3) Produce post drafts
- Extract the core insights and key facts.
- Write two variations:
  - X: a concise post or short thread with a strong hook and clear CTA.
  - LinkedIn: a professional post with brief context, 2–4 bullets or short paragraphs, and a CTA.
- Ask for tone preferences if not provided (e.g., analytical, bold, playful).

## 4) Create Typefully drafts (do not publish)
Requirements: `TYPEFULLY_API_KEY` and `curl`.

Determine the `social_set_id` in one of these ways:
- If the user provides a Typefully draft URL, extract `social_set_id` from the `a=` query parameter.
- Otherwise, list social sets:
```bash
curl -sS -H "Authorization: Bearer $TYPEFULLY_API_KEY" \\
  https://api.typefully.com/v2/social-sets
```

Create a draft for X + LinkedIn using the Typefully v2 API:
```bash
curl -sS -X POST \\
  -H "Authorization: Bearer $TYPEFULLY_API_KEY" \\
  -H "Content-Type: application/json" \\
  -d '{
    "content": "YOUR_POST_TEXT",
    "platforms": ["x", "linkedin"]
  }' \\
  https://api.typefully.com/v2/social-sets/SOCIAL_SET_ID/drafts
```

## 5) Report back
- Return the Typefully draft URL(s) for review.
- Do not publish or schedule without explicit user approval.
