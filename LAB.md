# SnapInventory Lab: Visual Inventory Listing from Photographs

**Course:** BS Artificial Intelligence (First Semester) — SEECS, NUST  
**Duration:** 3 Hours (180 Minutes)  
**Environment:** GitHub, GitHub Codespaces, GitHub Copilot Free, Python 3.12, Streamlit Community Cloud

---

## Overview

### Product Problem Statement
Manual inventory counting in warehouses, retail stores, and university equipment labs is slow, repetitive, and prone to human error. Industry AI applications address this by pairing a **pretrained computer-vision model** with a **human-in-the-loop software product**: the model inspects a photograph and proposes detected objects with confidence scores, while application code filters unreliable guesses, aggregates category counts, renders visual verification boxes, and exports a structured CSV report.

In this lab, you will work through the full product engineering lifecycle for **SnapInventory** — setting up a cloud development environment, exploring an existing codebase, implementing five Python functions, verifying behaviour with automated tests, pushing to GitHub, and deploying a live web application.

### Prerequisites
- A web browser and a free GitHub account.
- Basic Python familiarity (variables, lists, dictionaries, `for` loops, `if` statements, and functions).
- **No local installation, webcam, API key, or paid subscription is required.** The pretrained model and sample photos are bundled in the repository.

### Learning Objectives
By the end of this lab, you will be able to:
1. Fork a repository, work in a cloud IDE (**GitHub Codespaces**), and save changes with Git (`commit` and `push`).
2. Use **GitHub Copilot Free** in *Ask* mode to explore and understand an unfamiliar multi-file codebase.
3. Integrate a pretrained object detector into a Python data pipeline (loading, inference, confidence filtering, aggregation, and CSV export).
4. Validate software behaviour incrementally using **automated unit tests** independent of ML model outputs.
5. Deploy a Python AI web application to **Streamlit Community Cloud** and evaluate why human review remains necessary.

### Expected Deliverables
1. Your **GitHub profile** and public fork (`<your-username>/SnapInventory`) with your completed code pushed to `main`.
2. All **10 automated tests** passing (`python -m unittest discover -s tests -v`).
3. A **live deployed application URL** on Streamlit Community Cloud (or an instructor-approved Codespaces fallback).
4. A **1–2 sentence observation** explaining why a human operator should still review automated inventory counts.

### Estimated Schedule (180 Minutes)

| Phase | Activity | Est. Time | Required? |
| --- | --- | --- | --- |
| **Part 1** | GitHub, Codespaces, Copilot Free setup & first run | 25 min | Compulsory |
| **Part 2** | Repository architecture & guided codebase exploration | 20 min | Compulsory |
| **Part 3** | Implementing & testing the five TODOs | 65 min | Compulsory |
| **Part 4** | Human-in-the-loop review & pushing to GitHub | 15 min | Compulsory |
| **Part 5** | Deploying to Streamlit Community Cloud | 30 min | Compulsory |
| **Wrap-up** | Submission checklist verification & buffer | 15 min | Compulsory |
| **Extension** | Personalization & post-deployment update | 15 min | Optional |

*Total compulsory time: ~170 minutes (fits within the 180-minute lab).*

---

## Part 1: Workspace, Codespaces & Copilot Free Setup (25 min)

Complete every step in this section **before** editing any code. You will do all editing, testing, previewing, and Git operations inside **GitHub Codespaces**.

### 1.1 Create or Sign In to GitHub
1. Open [github.com](https://github.com/) and sign in. If you are new to GitHub, click **Sign up**, register with your email, pick a professional username, and verify your email.
2. Add your full name to your GitHub profile (**Profile icon → Settings → Public profile**) so your instructor can identify your submission.

### 1.2 Fork the Repository
1. Open the SnapInventory repository link provided by your instructor.
2. Click **Fork** (top right) → **Create fork**, keeping your username as the owner.
3. Confirm the page header shows **`<your-username> / SnapInventory`** and that the repository is **Public** (required for free Streamlit deployment later).

### 1.3 Open GitHub Codespaces
1. On your forked repository page, click the green **Code** button → **Codespaces** tab → **Create codespace on main**.
2. A Codespace is a cloud-hosted VS Code editor and Linux terminal running inside your browser tab. Wait 1–2 minutes while it automatically installs the Python packages listed in `requirements.txt`.

### 1.4 Enable GitHub Copilot Free
The Codespace pre-installs the **GitHub Copilot Chat** extension.
1. Click the **Copilot Chat** icon in the left or top-right bar (or press `Ctrl+Alt+I`).
2. If prompted, sign in with your GitHub account and activate **GitHub Copilot Free** (no credit card required).
3. In the chat box mode selector at the bottom, choose **Ask**. Use Copilot to explain code and concepts—do not ask it to write complete TODO solutions for you. *(If Copilot is unavailable, you can still complete the entire lab using the hints below.)*

### 1.5 First Minimal Task: Run Starter Tests & Launch the App
1. Open a terminal via **☰ → Terminal → New Terminal** (or click inside the **Terminal** tab at the bottom once package installation finishes).
2. Run the automated test suite to verify your baseline environment:
   ```bash
   python -m unittest discover -s tests -v
   ```
   **Expected result:** You should see **10 failures/errors** (`NotImplementedError`). This is **normal and expected** on the starter code—each test will turn green (`ok`) as you complete its matching TODO.
3. Now start the SnapInventory web app in the same terminal:
   ```bash
   python -m streamlit run app.py
   ```
4. When a notification pops up for port **8501**, click **Open in Browser**. (If you miss it, click the **Ports** tab beside **Terminal** and click the globe icon next to port `8501`.)
5. You should see two browser tabs: your **Codespace editor** and the **SnapInventory preview** showing the sample coffee photo and **`Lab in progress · TODO 1`**.
6. Leave Streamlit running in that terminal. Click the **`+`** icon in the terminal panel to open a **second terminal**—use this second terminal for running tests and Git commands during the lab.

---

## Part 2: Architecture & Guided Codebase Exploration (20 min)

Before writing code, understand how SnapInventory is organized. Each Python file begins with a short description at line 1 explaining its role.

### Repository Structure

| File / Folder | Role in the Application | Edit? |
| --- | --- | --- |
| `app.py` | Streamlit web UI: sidebar controls, caching, layout, and CSV download button. | Optional only |
| `photos.py` | Validates/decodes JPG/PNG photos and draws bounding boxes on the preview. | No |
| `detector.py` | **TODOs 1–2:** Initializes the pretrained detector and runs inference on a photo. | **Yes** |
| `vision.py` | Adapter that loads the bundled ONNX model (`model/nanodet.onnx`) and formats predictions. | No |
| `inventory.py` | **TODOs 3–5:** Filters detections by confidence, counts categories, and exports CSV text. | **Yes** |
| `tests/test_lab.py` | Automated behavioural tests for TODOs 1–5 (uses synthetic inputs, not live ML output). | No |
| `model/` & `samples/` | Bundled `NanoDet` CPU model weights, 80 COCO class labels, and 2 sample photos. | No |
| `requirements.txt` & `.streamlit/config.toml` | Pinned Python dependencies and Streamlit server/theme settings for cloud deployment. | No |

### Application Pipeline
When a user selects or uploads a photo, data flows through the modules in this order:

```text
Photo (samples/ or Upload)
  └─▶ photos.decode_photo()          [app.py -> photos.py]
        └─▶ detector.initialize_detector() & detect_objects()   [TODO 1 & 2 -> vision.py]
              └─▶ inventory.filter_predictions()                [TODO 3]
                    ├─▶ photos.draw_predictions()               [annotated image]
                    └─▶ inventory.count_labels()                [TODO 4]
                          └─▶ inventory.inventory_csv()         [TODO 5 -> download]
```

### Guided Exploration Activity
1. Open `app.py`, `detector.py`, and `inventory.py` in the editor and read the one-line description at the top of each file.
2. In **Copilot Chat (Ask mode)**, ask these two questions and read the responses:
   - *"Trace how a photo moves from `app.py` through `detector.py` and `inventory.py` to the CSV download button."*
   - *"Why does `app.py` put `@st.cache_resource` above `shared_detector()`?"*
3. Look at the **Coffee break** photo in your preview tab. Before coding, note two items you can see by eye that an automated inventory tool should detect.

---

## Part 3: Complete & Verify the Five TODOs (65 min)

You will edit **`detector.py`** (TODOs 1–2) and **`inventory.py`** (TODOs 3–5).

**Workflow for every TODO:**
1. Open the file named in the task and locate the `# TODO` comment.
2. Replace the `raise NotImplementedError(...)` line with your Python implementation. Keep the function name, parameters, and indentation unchanged.
3. Press **`Ctrl+S`** to save.
4. Run that TODO's automated test in your **second terminal** to verify your logic.
5. Switch to the **SnapInventory preview** tab (click **Rerun** if prompted) to see the live product update.

> **Why automated tests?** ML models can produce slightly different confidence scores across images, so `tests/test_lab.py` tests your functions with fixed synthetic inputs and stub detectors. This guarantees your Python logic is genuinely correct.

---

### TODO 1 · Initialize the Object Detector (`detector.py`)

- **Purpose:** Load the bundled pretrained `NanoDet` model once so the web app can cache and reuse it across photos.
- **Task Specification:** In `detector.py`, complete `initialize_detector()`. Call the already-imported function `load_model()` with no arguments and return the detector object it gives back.
- **Expected Behaviour:** Calling `initialize_detector()` invokes `load_model()` once and returns a `PhotoDetector` object with a `.predict(photo)` method.
- **Verification:**
  1. Terminal:
     ```bash
     python -m unittest tests.test_lab.TestTodo1 -v
     ```
     Both tests in `TestTodo1` should report `ok`.
  2. Preview: The app advances from **TODO 1** to **`Lab in progress · TODO 2`**.

<details>
<summary>Optional Hint</summary>

`load_model` is already imported at the top of `detector.py`. You only need a single `return` statement that calls `load_model()`.

</details>

---

### TODO 2 · Run Detection on a Photo (`detector.py`)

- **Purpose:** Pass the decoded image into the loaded detector to obtain raw object predictions.
- **Task Specification:** In `detector.py`, complete `detect_objects(model, photo)`. Call the `predict` method on `model`, passing `photo`, and return the list of predictions it returns.
- **Expected Behaviour:** Given a detector `model` and a `photo`, `detect_objects` returns a list of dictionaries in this format (or `[]` if nothing is detected):
  ```python
  {"label": "cup", "confidence": 0.82, "box": [4, 6, 40, 50]}
  ```
- **Verification:**
  1. Terminal:
     ```bash
     python -m unittest tests.test_lab.TestTodo2 -v
     ```
     Both tests in `TestTodo2` should report `ok`.
  2. Preview: The app advances to **`Lab in progress · TODO 3`**.

<details>
<summary>Optional Hint</summary>

A method is called on an object using a dot: `model.predict(photo)`. Return its result directly.

</details>

---

### TODO 3 · Filter Predictions by Confidence (`inventory.py`)

- **Purpose:** Raw object detectors emit many low-confidence guesses. Filtering keeps only predictions that meet the user's confidence slider threshold.
- **Task Specification:** In `inventory.py`, complete `filter_predictions(predictions, threshold)`. Create a new empty list, loop through `predictions`, and append each prediction dictionary whose `"confidence"` value is **greater than or equal to (`>=`)** `threshold`. Return the new list in its original order without modifying the input list.
- **Expected Behaviour:** With confidences `0.80, 0.49, 0.50` and `threshold = 0.50`, the first and third predictions are kept. If none qualify or the input is empty, return `[]`.
- **Verification:**
  1. Terminal:
     ```bash
     python -m unittest tests.test_lab.TestTodo3 -v
     ```
     Both tests in `TestTodo3` should report `ok`.
  2. Preview: Bounding boxes appear on **Coffee break** at threshold `0.35`. Drag the slider to `1.00` and all boxes disappear; set it back to `0.35`. The app now shows **`Lab in progress · TODO 4`**.

<details>
<summary>Optional Hint</summary>

Access a prediction's score with `item["confidence"]`. Check `if item["confidence"] >= threshold:` and append the entire `item` dictionary to your new list.

</details>

---

### TODO 4 · Count Each Object Category (`inventory.py`)

- **Purpose:** Aggregate individual bounding-box detections into an inventory summary (quantity per item category).
- **Task Specification:** In `inventory.py`, complete `count_labels(predictions)`. Build and return a dictionary mapping each prediction's `"label"` string to the number of times it appears in `predictions`.
- **Expected Behaviour:** Predictions with labels `["cup", "bottle", "cup"]` return `{"cup": 2, "bottle": 1}`. An empty list `[]` returns `{}`.
- **Verification:**
  1. Terminal:
     ```bash
     python -m unittest tests.test_lab.TestTodo4 -v
     ```
     Both tests in `TestTodo4` should report `ok`.
  2. Preview: Switch the sidebar photo to **Chelsea the cat** at `0.35`. The inventory table should list `cat` with count `1`, matching the single bounding box. The app now shows **`Lab in progress · TODO 5`**.

<details>
<summary>Optional Hint</summary>

Start with `counts = {}`. Inside your loop, get `label = item["label"]`. If `label` is already in `counts`, add `1` to `counts[label]`; otherwise set `counts[label] = 1` (or use `counts[label] = counts.get(label, 0) + 1`).

</details>

---

### TODO 5 · Export the Inventory as CSV (`inventory.py`)

- **Purpose:** Produce a standard CSV file so inventory counts can be imported into spreadsheets or enterprise stock systems.
- **Task Specification:** In `inventory.py`, complete `inventory_csv(counts)`. The starter code already creates an in-memory buffer and writes the header row `["category", "count"]`. Replace the `raise NotImplementedError(...)` line with a loop over `counts` that calls `writer.writerow([category, count])` for each entry. Leave `return output.getvalue()` at the end.
- **Expected Behaviour:** `{"cup": 2, "dining table": 1}` produces:
  ```csv
  category,count
  cup,2
  dining table,1
  ```
  An empty dictionary `{}` produces only the header row `category,count`.
- **Verification:**
  1. Terminal:
     ```bash
     python -m unittest tests.test_lab.TestTodo5 -v
     ```
     Both tests in `TestTodo5` should report `ok`.
  2. Preview: On **Chelsea the cat** at `0.35`, click **Download inventory CSV** and open the downloaded file. It should contain `category,count` followed by `cat,1`.

<details>
<summary>Optional Hint</summary>

Loop through key-value pairs with `for category, count in counts.items():` and call `writer.writerow([category, count])` inside the loop.

</details>

---

### Run the Full Test Suite
Before moving on, run all tests together in your second terminal:
```bash
python -m unittest discover -s tests -v
```
Confirm the summary ends with **`Ran 10 tests ... OK`**.

---

## Part 4: Human-in-the-Loop Evaluation & Saving to GitHub (15 min)

### 4.1 Evaluate Model Reliability
1. Switch back to **Coffee break** in the preview.
2. Move the **Minimum confidence** slider from `0.20` up to `1.00`. Notice how lower thresholds catch more items (or add false positives) while higher thresholds miss real items.
3. Write **1–2 sentences** (to submit with your lab) explaining what the model missed or mislabeled and why an industrial inventory pipeline still needs a human reviewer.
4. *(Optional)* Try **Upload** with a non-sensitive JPG or PNG photo (under 5 MiB). Images are processed in memory and not saved to disk.

### 4.2 Commit & Push Your Changes to GitHub
Save your completed code from Codespaces to your GitHub fork:
1. In the left sidebar, click **Source Control** (the branching-lines icon).
2. Under **Changes**, click **`+`** next to `detector.py` and `inventory.py` to stage them.
3. Enter a clear commit message (for example, `Complete SnapInventory detection and inventory TODOs`) and click **Commit**.
4. Click **Sync Changes** (or **Push**) to upload your commit to GitHub.
5. Open `https://github.com/<your-username>/SnapInventory` in a browser tab and refresh to confirm your updated files appear on `main`.

---

## Part 5: Deploy to Streamlit Community Cloud — Compulsory Milestone (30 min)

Shipping a working product to real users is a core part of AI engineering. In this compulsory milestone, you will deploy your public GitHub fork to **Streamlit Community Cloud** (free tier).

### 5.1 Deploy Your Public Fork
1. Verify that your GitHub repository `<your-username>/SnapInventory` is **Public** and contains your pushed commit on `main`.
2. Open [share.streamlit.io](https://share.streamlit.io/) and click **Continue with GitHub** to sign in.
3. Click **Create app** → **Deploy a public app from GitHub**.
4. Fill in the deployment form:
   - **Repository:** `<your-username>/SnapInventory`
   - **Branch:** `main`
   - **Main file path:** `app.py`
   - Click **Advanced settings** and set **Python version** to **`3.12`**.
5. Click **Deploy**. Wait 2–4 minutes while Streamlit installs `requirements.txt` and starts your app.

### 5.2 Verify Your Live Application
1. Once the app loads, copy your public `https://<your-app>.streamlit.app` URL.
2. Open that URL in a **Private / Incognito** browser window (signed out) to confirm anyone can access it.
3. Test **Coffee break**, **Chelsea the cat**, the confidence slider, and **Download inventory CSV**.

### 5.3 Codespaces Fallback (Hosting or Network Failure Only)
If Streamlit Community Cloud is unreachable due to campus network restrictions, account provisioning delays, or platform downtime:
1. Keep `python -m streamlit run app.py` running in Codespaces.
2. Open the **Ports** tab, right-click port `8501`, and set **Port Visibility → Public** temporarily for grading, or demonstrate your running preview directly to your instructor/TA.
3. Note `"Used Codespaces fallback due to [reason]"` in your submission.

### 5.4 Stop Your Codespace When Done
After finishing the lab (and any optional extension below), open [github.com/codespaces](https://github.com/codespaces), click **`...`** beside your SnapInventory Codespace, and choose **Stop codespace** so you preserve your free monthly hours.

---

## Optional Extension (If Time Permits): Personalization & Live Update (15 min)

*Attempt this section only after your compulsory deployment is working.*

In real teams, pushing an update to `main` automatically updates the live production app (**continuous deployment**).
1. In Codespaces, open `app.py` and make one small personalization:
   - Update `st.title("SnapInventory")` or `st.write(...)` to reflect a specific industry domain and your name (for example, `st.title("SnapInventory — SEECS Lab Stock Checker")` and a short caption with your name).
2. Save (`Ctrl+S`) and verify the change in your Codespaces preview, then re-run `python -m unittest discover -s tests -v` to confirm all 10 tests still pass.
3. Stage `app.py`, commit with a descriptive message (e.g., `Personalize app title for SEECS lab inventory`), and **Push** to `main`.
4. Wait ~1 minute and refresh your live `*.streamlit.app` URL to see your update go live automatically.

---

## Final Submission Checklist

Verify every item before submitting to your course portal:

- [ ] **GitHub Profile:** Active GitHub account with your real name set on your profile.
- [ ] **GitHub Repository:** Public fork `https://github.com/<your-username>/SnapInventory` with your completed `detector.py` and `inventory.py` committed and pushed to `main`.
- [ ] **Automated Tests:** Full suite (`python -m unittest discover -s tests -v`) passes all **10 tests** (`OK`).
- [ ] **Live Application:** Working `*.streamlit.app` URL tested in an incognito window (or instructor-approved Codespaces fallback).
- [ ] **Reflection:** 1–2 sentence observation on detector accuracy, confidence thresholds, and human-in-the-loop review.
- [ ] **Codespace Stopped:** Stopped at [github.com/codespaces](https://github.com/codespaces) after completing the lab.

---

## Troubleshooting

- **`ModuleNotFoundError` after Codespace starts:** Run `python -m pip install -r requirements.txt` in the terminal, then restart Streamlit.
- **Preview tab closed or didn't open:** Open the **Ports** tab next to **Terminal** and click the globe icon for port `8501`.
- **Streamlit Cloud build fails:** Check **Manage app → Logs** in the bottom-right corner of Streamlit Cloud. Confirm Python `3.12` was selected in **Advanced settings** and that `requirements.txt` was not modified.
- **Git push asks for credentials or fails:** Make sure you forked the repository under your own username (`<your-username>/SnapInventory`) rather than opening the instructor's repository directly.
