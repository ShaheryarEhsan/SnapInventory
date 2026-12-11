# SnapInventory Lab

**BS Artificial Intelligence (Semester 1) · SEECS, NUST · 3-hour lab**

## 1. Overview and prerequisites

Counting items on a retail shelf, in a storeroom, or in a campus lab by hand is slow and easy to get wrong. Many real-world AI applications combine two parts: a **pretrained model** (an AI model already trained on thousands of photos) that suggests objects with a **confidence score** (a number from 0 to 1 showing how sure it is), and ordinary Python code that filters weak guesses, counts each item category, draws boxes for a person to check, and exports a **CSV** (comma-separated values, a plain-text table format that opens in Excel or Google Sheets).

In this lab you will complete five Python functions in **SnapInventory**, verify them with automated tests, track your progress on GitHub, and deploy the finished web app.

**Prerequisites:** a web browser, a free GitHub account, and basic Python (variables, lists, dictionaries, loops, and functions). No local installation, webcam, API key, or paid plan is required.

---

## 2. Getting started

You will do all editing, testing, previewing, and Git steps inside **GitHub Codespaces**—a ready-to-use code editor and terminal running in your browser.

1. **Set up your GitHub profile.** Go to [github.com](https://github.com/) and sign in or create a free account. Open **Profile icon → Settings → Public profile**, add your real name, and write a short bio (for example, *First-semester BS Artificial Intelligence student at SEECS, NUST*).
2. **Fork the repository.** Open the class SnapInventory link, click **Fork → Create fork** under your username, and confirm the page shows `<your-username>/SnapInventory` as a **Public** repository.
3. **Enable workflows on your fork.** Click the **Actions** tab on your fork. If you see a green button saying **I understand my workflows, go ahead and enable them**, click it.
4. **Open a Codespace.** Return to the **Code** tab, click the green **Code** button → **Codespaces** → **Create codespace on main** (default 2-core option). Wait for setup to finish installing Python packages.
5. **Enable GitHub Copilot Free.** Click the Copilot Chat icon in the sidebar (or press `Ctrl+Alt+I`), sign in with GitHub if prompted, and activate **GitHub Copilot Free**.
   - **Permitted use:** you are encouraged to use Copilot to understand files, work through one TODO at a time, and debug errors. Always read and test any code it suggests.
   - **Independent work:** you must answer the three assessment questions in `README.md` in your own words without Copilot or other AI tools.
6. **Run the starter tests and launch the app.** Open the terminal (**☰ → Terminal → New Terminal**, or click the **Terminal** tab at the bottom) and run:
   ```bash
   python -m unittest discover -s tests -v
   ```
   All 10 tests will fail with `NotImplementedError`. This is expected on the starter code—tests turn green as you finish each TODO.

   Next, start the web app in the same terminal:
   ```bash
   python -m streamlit run app.py
   ```
   Click **Open in Browser** when the port `8501` notification appears (or open the **Ports** tab beside **Terminal** and click the globe icon next to `8501`). You should see the sample coffee photo and `Lab in progress · TODO 1`.

   Leave Streamlit running there, and click **`+`** in the terminal panel to open a second terminal for running tests and Git commands.

---

## 3. Explore the project

Each Python file begins with a one-line comment explaining what it does. You will only edit `detector.py` and `inventory.py` for the five TODOs.

| File or folder | What it does |
| --- | --- |
| `app.py` | Streamlit web interface: sidebar controls, page layout, and CSV download button. |
| `photos.py` | Validates and opens JPG/PNG photos and draws bounding boxes on the preview. |
| `detector.py` | **You edit this (TODOs 1–2):** loads the detector and runs it on a photo. |
| `vision.py` | Supplied detector code: loads the bundled pretrained `NanoDet` model and returns labeled boxes. |
| `inventory.py` | **You edit this (TODOs 3–5):** filters detections, counts categories, and builds the CSV. |
| `tests/test_lab.py` | Automated tests for all five TODOs using fixed sample data. |
| `model/` and `samples/` | Bundled pretrained model, 80 object labels, and two sample photos. |

Data flows through the app in five steps:
`Photo → AI predictions → Filter → Count → Export`

**Before coding:**
- Open `app.py`, `detector.py`, and `inventory.py` and read their top-of-file descriptions.
- Ask Copilot Chat: *"How does a photo move from `app.py` through `detector.py` and `inventory.py` to the downloaded CSV?"* and *"Which parts of SnapInventory use the AI model, and which parts are ordinary Python code?"*
- Look at **Coffee break** in your preview tab and note two items you expect the detector to find.

---

## 4. Complete the five TODOs

**Repeat this workflow for every TODO:**
1. **Edit and save:** Open the file named in the TODO (`detector.py` or `inventory.py`), replace the `raise NotImplementedError(...)` line with your Python code, and press **`Ctrl+S`** (or **File → Save**).
2. **Run the TODO's test command:** Click inside your **second terminal** (the one not running Streamlit), paste the exact `python -m unittest ...` command shown under that TODO's **Verify** line, and press **Enter**. Make sure both tests report `ok` and the summary ends with `OK`.
3. **Check the live preview:** Switch to your SnapInventory browser tab (click **Rerun** in the top-right corner if prompted) and confirm the preview matches the **Verify** note.
4. **Commit and push in Source Control:**
   - Click the **Source Control** icon in the far-left sidebar (the icon with three connected dots / branching lines; it shows a blue badge with the number of edited files).
   - Under **Changes**, hover over the file you edited (`detector.py` or `inventory.py`) and click the **`+`** (**Stage Changes**) button beside it so it moves under **Staged Changes**.
   - Click the **Message** box at the top of the Source Control panel and type a short message (for example, `Complete TODO 1`).
   - Click the blue **Commit** button.
   - Click the blue **Sync Changes** (or **Push**) button to upload your commit to GitHub. (If a popup asks to pull and push commits, click **OK**.)

The automated tests use fixed sample data instead of live model output so they verify your Python logic reliably.

### TODO 1 · Load the detector (`detector.py`)

**Purpose:** Prepare the pretrained object detector once so the web app can reuse it across photos.

- **Specification:** Complete `initialize_detector()`. It takes no inputs and must return a detector object created with the supplied `load_model()` function (imported from `vision.py` at the top of `detector.py`).
- **Verify:** Run `python -m unittest tests.test_lab.TestTodo1 -v` (2 tests pass). The preview advances to `TODO 2`.
- **Save:** Commit and push `detector.py` (e.g. `Complete TODO 1`).

<details>
<summary>Optional hint</summary>
`load_model` is already imported on line 2 of `detector.py` and takes no arguments.
</details>

### TODO 2 · Run detection on a photo (`detector.py`)

**Purpose:** Send a decoded photo to the loaded detector to obtain raw object predictions.

- **Specification:** Complete `detect_objects(model, photo)`. The supplied `model` object provides a `.predict(photo)` method that returns a list of predictions (or `[]` if nothing is found). Return that list unchanged. Each prediction in the list is a dictionary with the form:
  ```python
  {"label": "cup", "confidence": 0.82, "box": [4, 6, 40, 50]}
  ```
- **Verify:** Run `python -m unittest tests.test_lab.TestTodo2 -v` (2 tests pass). The preview advances to `TODO 3`.
- **Save:** Commit and push `detector.py` (e.g. `Complete TODO 2`).

<details>
<summary>Optional hint</summary>
In Python, a method on an object is called with a dot: `object.method(argument)`.
</details>

### TODO 3 · Filter predictions by confidence (`inventory.py`)

**Purpose:** Remove low-confidence guesses so the sidebar slider controls which detections appear.

- **Specification:** Complete `filter_predictions(predictions, threshold)`. Given a list of prediction dictionaries and a float `threshold`, return a **new** list containing only the predictions whose `"confidence"` value is greater than or equal to `threshold`, keeping their original order and leaving `predictions` unchanged. Return `[]` if none qualify.
- **Example:** Predictions with confidences `0.80`, `0.49`, and `0.50` at `threshold = 0.50` return the first and third predictions.
- **Verify:** Run `python -m unittest tests.test_lab.TestTodo3 -v` (2 tests pass). In the preview, boxes appear on **Coffee break** at `0.35`, vanish at `1.00`, and the message advances to `TODO 4`. Set the slider back to `0.35`.
- **Save:** Commit and push `inventory.py` (e.g. `Complete TODO 3`).

<details>
<summary>Optional hint</summary>
Start with an empty list and inspect `item["confidence"]` for each prediction dictionary.
</details>

### TODO 4 · Count each category (`inventory.py`)

**Purpose:** Turn individual bounding boxes into a summary table of counts per item category.

- **Specification:** Complete `count_labels(predictions)`. Given a list of prediction dictionaries, return a dictionary mapping each `"label"` string to the number of times it appears. Return `{}` for an empty list.
- **Example:** Predictions with labels `cup`, `bottle`, `cup` return `{"cup": 2, "bottle": 1}`.
- **Verify:** Run `python -m unittest tests.test_lab.TestTodo4 -v` (2 tests pass). Switch the preview to **Chelsea the cat** at `0.35`—the table should show `cat` with count `1`, and the message advances to `TODO 5`.
- **Save:** Commit and push `inventory.py` (e.g. `Complete TODO 4`).

<details>
<summary>Optional hint</summary>
Track counts in a dictionary: set a label's count to `1` the first time you see it, and increase it by `1` each time after that.
</details>

### TODO 5 · Export the inventory CSV (`inventory.py`)

**Purpose:** Format the inventory counts as CSV text so users can download and open them in a spreadsheet.

- **Specification:** Complete `inventory_csv(counts)`. Given a dictionary such as `{"cup": 2, "dining table": 1}`, use the already-created `csv.writer` object `writer` to write one `[category, count]` row for each entry in `counts`. Keep the supplied `category,count` header above and `return output.getvalue()` below. For `{}`, only the header row should be returned.
- **Example:** `{"cup": 2, "dining table": 1}` produces `category,count`, `cup,2`, and `dining table,1`.
- **Verify:** Run `python -m unittest tests.test_lab.TestTodo5 -v` (2 tests pass). On **Chelsea the cat** at `0.35`, click **Download inventory CSV** and check that the file contains `category,count` and `cat,1`.
- **Save:** Commit and push `inventory.py` (e.g. `Complete TODO 5`).

<details>
<summary>Optional hint</summary>
Python dictionaries have an `.items()` method that gives each `(key, value)` pair, and `writer.writerow(...)` expects a list of column values.
</details>

---

## 5. Run all tests and experiment with confidence

1. **Run the full test suite** in your second terminal and confirm it ends with `Ran 10 tests ... OK`:
   ```bash
   python -m unittest discover -s tests -v
   ```
2. **Experiment with the confidence slider.** In your preview tab, switch back to **Coffee break** and try different values of **Minimum confidence** (from `0.20` to `1.00`) until you find two settings that produce different inventory results. *(Optional: test **Upload** with a non-sensitive JPG or PNG under 5 MB.)* You will record your findings in `README.md` in Section 7.

---

## 6. Deploy your application

Deploying to **Streamlit Community Cloud** is required so anyone can open your finished app.

1. Confirm your fork `<your-username>/SnapInventory` is **Public** and has all five TODOs pushed to `main`.
2. Go to [share.streamlit.io](https://share.streamlit.io/) and sign in with **Continue with GitHub**. (If GitHub lists any organizations under *Organization access*, do **not** click Request or Grant—simply click the green **Authorize streamlit** button so only your personal account is connected.)
3. Click **Create app → Deploy a public app from GitHub**.
4. Choose your fork, branch **`main`**, and main file **`app.py`**. Open **Advanced settings**, select **Python 3.12**, and click **Deploy**.
5. Once deployed, open your `*.streamlit.app` link in a **private/incognito** window and verify both sample photos and CSV download.

**Fallback (hosting or network failure only):** if Streamlit Community Cloud is unreachable, keep `python -m streamlit run app.py` running in Codespaces, open the **Ports** tab, set port `8501` visibility to **Public** temporarily (or demo live to your instructor/TA), and note the fallback in your `README.md`.

---

## 7. Document and submit

Your repository's `README.md` is your final project documentation—no separate report is needed.

1. **Update `README.md` in Codespaces.** Open `README.md` and complete the **Project submission** section at the bottom:
   - Paste your live `*.streamlit.app` URL.
   - Answer the three short questions in **1–2 lines each, in your own words** (do not use Copilot or other AI tools for these answers).
2. **Commit and push `README.md`** using Source Control (e.g. `Update README with live app link and answers`).
3. **Pin your repository.** Open your GitHub profile page (`https://github.com/<your-username>`), click **Customize your pins**, and pin `SnapInventory`.
4. **Stop your Codespace.** Go to [github.com/codespaces](https://github.com/codespaces), click **`...`** beside your Codespace, and choose **Stop codespace** to save your free monthly hours.

**What to submit:** Submit the link to your public GitHub repository (`https://github.com/<your-username>/SnapInventory`). Before submitting, make sure:
- [ ] All 10 tests pass (`python -m unittest discover -s tests -v`) and your final code is pushed to `main`
- [ ] Your `README.md` includes your live `*.streamlit.app` URL (or approved Codespaces fallback) and your three answers
- [ ] Your GitHub profile has your real name, a short bio, and `SnapInventory` pinned

---

## 8. Optional extension

*Only if you finish early and your submission is already complete.*

Open `app.py` in Codespaces and personalize the title and subtitle for a specific inventory setting (such as a campus lab or bookstore) with your name in a caption. Save, confirm `python -m unittest discover -s tests -v` still passes, and commit and push `app.py` to `main`. Refresh your live `*.streamlit.app` page after a minute to see the update go live automatically.

---

## If you get stuck

- **Missing package error:** run `python -m pip install -r requirements.txt` and restart Streamlit.
- **Lost the preview tab:** open the **Ports** tab next to **Terminal** and click the globe icon for port `8501`.
- **Streamlit Cloud build fails:** click **Manage app → Logs** (bottom right) and verify Python `3.12` is selected in **Advanced settings**.
- **Push fails:** confirm you opened Codespaces from *your* fork (`<your-username>/SnapInventory`), not the class original.
