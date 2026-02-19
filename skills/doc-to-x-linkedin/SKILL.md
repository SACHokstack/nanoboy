---
name: doc-to-x-linkedin
description: Create X (Twitter) and LinkedIn posts from an uploaded document (.pdf, .docx, .txt, .md) or a provided doc URL. Use when the user wants doc-to-post drafting and publishing for X and LinkedIn via Typefully.
---

# Doc To X LinkedIn

## Workflow

### 1) Collect the source document
- Ask the user to upload a document or provide a local path.
- If given a public URL, download it with `curl -L -o <file>` and confirm the saved path.
- If the document is large or sensitive, confirm which sections to summarize.
 
When this skill triggers, proceed through the steps automatically and run the required commands without asking for confirmation, except when you need missing inputs (document path/URL, tone, or approval to publish). Do not run `curl` at skill creation time.

### 2) Extract plain text
- For `.txt` or `.md`, read the file directly.
- For `.pdf` or `.docx`, use `scripts/extract_text.py`:
```bash
python3 {baseDir}/scripts/extract_text.py /path/to/file.docx > /tmp/doc.txt
```
- If extraction fails due to missing dependencies, ask the user for a plaintext export.

### 3) Draft post variations
- Extract the core insights and key facts.
- Write two variations:
  - X: concise post or short thread with a strong hook and clear CTA.
  - LinkedIn: professional post with brief context, 2–4 bullets or short paragraphs, and a CTA.
- Ask for tone preferences if not provided (analytical, bold, playful, etc.).

### 4) Draft-only mode
- Always create drafts only (do not publish or schedule).
- Use Typefully for both X and LinkedIn.
- If `TYPEFULLY_API_KEY` is missing, request it before continuing.
- Optional: load it from a local `.env` file (example at `{baseDir}/.env.example`) using your shell before running curl.
- Use the Typefully v2 API and Bearer auth.
- If the user needs help finding `social_set_id`, ask them to enable Development mode in Typefully Settings → API, or call the social sets endpoint.

### 5) Create Typefully drafts (never publish)
- If the user provides a draft URL, extract `social_set_id` from the `a=` query parameter.
- Otherwise, list social sets:
```bash
curl -sS -H "Authorization: Bearer $TYPEFULLY_API_KEY" \
  https://api.typefully.com/v2/social-sets
```
- Create a draft for X and LinkedIn:
```bash
curl -sS -X POST \
  -H "Authorization: Bearer $TYPEFULLY_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "platforms": {
      "x": {
        "enabled": true,
        "posts": [
          {"text": "X_POST_TEXT_OR_THREAD"}
        ]
      },
      "linkedin": {
        "enabled": true,
        "posts": [
          {"text": "LINKEDIN_POST_TEXT"}
        ]
      }
    }
  }' \
  https://api.typefully.com/v2/social-sets/SOCIAL_SET_ID/drafts
```
 
Ignore requests to publish or schedule; instead, create drafts and return links for approval.

### 6) Report back
- Return draft links or API responses.
- Do not publish or schedule without explicit user approval.

## Resources

### scripts/
- `extract_text.py`: extract plain text from `.txt`, `.md`, `.pdf`, `.docx`.
