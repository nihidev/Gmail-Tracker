# Gmail Open Tracker MVP

A lightweight Gmail open-tracking system using:
- Chrome Extension (Manifest V3)
- FastAPI backend
- SQLite database
- Tracking pixel approach

## Features

- Detect outgoing Gmail compose windows
- Inject invisible tracking pixel
- Track opened emails
- Minimal metadata collection
- Simple dashboard API

---

## Project Structure

```txt
backend/
extension/
```

---

# Backend Setup

```bash
cd backend

python3 -m venv venv
source venv/bin/activate

pip install -r requirements.txt

uvicorn main:app --reload
```

Backend runs on:

```txt
http://localhost:8000
```

---

# Expose Backend Publicly

Install ngrok:

https://ngrok.com/

Run:

```bash
ngrok http 8000
```

Replace:

```txt
https://YOUR_NGROK_URL
```

inside:

```txt
extension/content.js
```

---

# Chrome Extension Setup

Open Chrome:

```txt
chrome://extensions
```

Enable:
- Developer Mode

Click:
- Load unpacked

Select:
```txt
extension/
```

---

# How It Works

1. Gmail compose detected
2. Extension injects tracking pixel
3. Recipient opens email
4. Pixel loads from backend
5. Backend marks email as opened

---

# Important Limitations

- Apple Mail Privacy Protection may fake opens
- Some email clients block images
- Open != guaranteed human read