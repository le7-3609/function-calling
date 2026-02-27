# 🤖 AI Task Manager

Manage your daily tasks through a simple chat interface — no complex UI needed.

Instead of navigating menus to add, update, view, or delete tasks, just describe what you need in plain text and let the AI agent handle the rest.

> "I have an event next week" · "Update the report deadline" · "What's on my plate tomorrow?"

---

## 🛠️ Tech Stack

- **Python** — backend language
- **FastAPI** — web API framework
- **Google Gemini** — AI agent (function calling)
- **Swagger UI** — built-in interactive API docs

---

## ⚙️ Setup

### 1. Clone the repository

```bash
git clone <repo-url>
cd function-calling
```

### 2. Install dependencies

Requires [uv](https://docs.astral.sh/uv/).

```bash
uv sync
```

### 3. Set your Gemini API key

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_api_key_here
```

Get a free API key at [https://aistudio.google.com/app/apikey](https://aistudio.google.com/app/apikey).

---

## ▶️ Run the server

```bash
uv run python main.py
```

The server starts at `http://localhost:8000`.

---

## 💬 Chat via Swagger UI

1. Open your browser and go to **[http://localhost:8000/docs](http://localhost:8000/docs)**
2. Click on **`POST /items/`** to expand it
3. Click **"Try it out"**
4. In the `message` field, type your request in plain text, for example:
   - `"Add a task to submit the quarterly report by next Sunday"`
   - `"Show me all my pending tasks"`
   - `"Mark task 3 as completed"`
   - `"Delete the meeting task"`
5. Click **"Execute"**
6. The AI response appears in the **Response body** below

---

## 📦 Task Fields

| Field | Description |
|---|---|
| `code` | Auto-generated unique ID |
| `title` | Task title |
| `description` | Optional details |
| `task_type` | e.g. `work`, `personal`, `urgent` |
| `start_date` | Format: `YYYY-MM-DD` |
| `end_date` | Deadline — format: `YYYY-MM-DD` |
| `status` | `pending`, `active`, `completed` |

---

## 🔌 API Endpoint

| Method | Path | Description |
|---|---|---|
| `POST` | `/items/` | Send a message to the AI agent |

**Query parameter:** `message` (string) — your free-text request.

---

## ❗ Error Responses

| Status | Meaning |
|---|---|
| `400` | Empty message or bad request |
| `401` | Invalid or missing Gemini API key |
| `404` | Task not found |
| `429` | Gemini rate limit exceeded |
| `500` | Internal server error |
| `502` | Gemini API unavailable |
