# SnapInventory Lab

**BS Artificial Intelligence (Semester 1) · SEECS, NUST · 3 hours**

## 1. Overview and prerequisites

Counting stock on a retail shelf, in a storeroom, or in a campus lab by hand is slow and easy to get wrong. Many real-world AI tools take a simpler approach: a pretrained vision model looks at a photograph and suggests what objects are there, while regular Python code filters out weak guesses, counts each item type, draws boxes for a person to check, and exports a CSV file.

In this lab you will complete five Python functions inside **SnapInventory**, verify them with automated tests, push your work to GitHub, and deploy the finished web app.

**What you need:** a web browser, a free GitHub account, and basic Python (variables, lists, dictionaries, loops, and functions). Nothing needs to be installed on your computer, and no webcam, API key, or paid plan is required.

**Suggested pacing (180 minutes total):**
Setup and exploration (40 min) · Five TODOs (65 min) · Testing, model check and GitHub push (20 min) · Deployment (30 min) · Submission check and buffer (25 min).

---

## 2. Getting started

Do everything in this lab inside **GitHub Codespaces**—your code editor, terminal, preview, and Git tools all live in the browser.

1. **Sign in to GitHub.** Go to [github.com](https://github.com/) and sign in or create a free account. Open your profile settings (**Profile icon → Settings → Public profile**) and add your real name so your instructor can identify your work.
2. **Fork the repository.** Open the class SnapInventory link, click **Fork → Create fork** under your username, and confirm the page shows `<your-username>/SnapInventory` as a **Public** repository.
3. **Enable GitHub Actions on your fork.** Click the **Actions** tab on your forked repository. If GitHub shows a green button saying **I understand my workflows, go ahead and enable them**, click it. This lets GitHub run the automated tests whenever you push.
4. **Open a Codespace.** Go back to the **Code** tab, click the green **Code** button → **Codespaces** → **Create codespace on main** (default 2-core machine). Wait 1–2 minutes for Python packages to install.
5. **Set up GitHub Copilot Free.** Click the Copilot Chat icon in the sidebar (or press `Ctrl+Alt+I`), sign in with GitHub if prompted, and activate **GitHub Copilot Free**. Switch the chat mode to **Ask**. Use Copilot to understand code, trace examples, or debug errors on one task at a time—not to write whole solutions for you.
6. **Run the starter tests and launch the app.** Open the terminal (**☰ → Terminal → New Terminal**, or click the **Terminal** tab at the bottom) and run:
   ```bash
   python -m unittest discover -s tests -v
   ```
   All 10 tests will fail with `NotImplementedError`. That is expected on the starter code—each pair of tests will pass once you finish its TODO.

   Next, start the web app in the same terminal:
   ```bash
   python -m streamlit run app.py
   ```
   Click **Open in Browser** when the port `8501` notice appears (or open the **Ports** tab beside **Terminal** and click the globe icon next to `8501`). You should see the sample coffee photo and `Lab in progress · TODO 1`.

   Leave Streamlit running there, and click **`+`** in the terminal panel to open a second terminal for running tests and Git commands.

---

## 3. Explore the project

Each Python file begins with a one-line comment explaining what it does. You will only edit `detector.py` and `inventory.py`.

| File or folder | What it does |
| --- | --- |
| `app.py` | Streamlit web page: sidebar controls, model caching, layout, and CSV download. |
| `photos.py` | Decodes uploaded JPG/PNG images and draws bounding boxes on the preview. |
| `detector.py` | **You edit this (TODOs 1–2):** loads the detector and runs it on a photo. |
| `vision.py` | Loads the bundled `NanoDet` ONNX model and formats its raw detections. |
| `inventory.py` | **You edit this (TODOs 3–5):** filters detections, counts categories, and builds the CSV. |
| `tests/test_lab.py` | Automated tests for all five TODOs using fixed sample data. |
| `model/` and `samples/` | Bundled CPU model weights, 80 object labels, and two sample photos. |

Data moves through the app in one chain:
`app.py` → `photos.decode_photo` → `detector` (`vision.py`) → `inventory.filter_predictions` → `photos.draw_predictions` & `inventory.count_labels` → `inventory.inventory_csv`.

**Quick check before coding:**
- Open `app.py`, `detector.py`, and `inventory.py` and read their top-of-file descriptions.
- Ask Copilot Chat (in *Ask* mode): *"How does a photo move from `app.py` through `detector.py` and `inventory.py` to the CSV download?"* and *"Why does `shared_detector()` in `app.py` use `@st.cache_resource`?"*
- Look at the **Coffee break** photo in your preview tab and note two items you expect the detector to find.

---

## 4. Complete the five TODOs

For each task: edit the named file, replace `raise NotImplementedError(...)` with your code, press `Ctrl+S` to save, run that task's test in your second terminal, and check the preview tab (click **Rerun** if asked).

The tests use fixed sample inputs rather than live model output so they check your Python logic reliably. If you get stuck on a bug, ask Copilot to help trace your function on a small example.

### TODO 1 · Load the detector (`detector.py`)

The app caches one detector so the model is not reloaded for every photo. Complete `initialize_detector()` by calling `load_model()` with no arguments and returning the detector it gives you.

- **Test:** `python -m unittest tests.test_lab.TestTodo1 -v`
- **Preview:** advances to `Lab in progress · TODO 2`.

<details>
<summary>Optional hint</summary>
Check what is already imported on line 2 of `detector.py`. This function only needs a single `return` line.
</details>

### TODO 2 · Run detection on a photo (`detector.py`)

Once the detector is loaded, the app passes it a decoded photo to get raw predictions. Complete `detect_objects(model, photo)` by calling the detector's `predict` method with `photo` and returning its list of predictions.

Each item in that list looks like:
```python
{"label": "cup", "confidence": 0.82, "box": [4, 6, 40, 50]}
```

- **Test:** `python -m unittest tests.test_lab.TestTodo2 -v`
- **Preview:** advances to `Lab in progress · TODO 3`.

<details>
<summary>Optional hint</summary>
Call a method on an object using a dot: `object.method(argument)`.
</details>

### TODO 3 · Filter predictions by confidence (`inventory.py`)

Object detectors return weak guesses alongside strong ones, so the sidebar slider lets users set a minimum confidence. Complete `filter_predictions(predictions, threshold)` to return a new list containing only the predictions whose `"confidence"` is greater than or equal to `threshold`, keeping their original order and without modifying `predictions`.

**Example:** confidences `0.80, 0.49, 0.50` with `threshold = 0.50` keep the first and third predictions. If none qualify, return `[]`.

- **Test:** `python -m unittest tests.test_lab.TestTodo3 -v`
- **Preview:** boxes appear on **Coffee break** at `0.35`, disappear at `1.00`, and the message advances to `TODO 4`. Set the slider back to `0.35`.

<details>
<summary>Optional hint</summary>
Create an empty list, loop through `predictions`, check the `"confidence"` key of each dictionary, and append matching dictionaries to your new list.
</details>

### TODO 4 · Count each category (`inventory.py`)

To turn individual bounding boxes into an inventory table, the app needs a count for each object label. Complete `count_labels(predictions)` to return a dictionary mapping each `"label"` to how many times it appears.

**Example:** labels `cup, bottle, cup` give `{"cup": 2, "bottle": 1}`. An empty list gives `{}`.

- **Test:** `python -m unittest tests.test_lab.TestTodo4 -v`
- **Preview:** switch to **Chelsea the cat** at `0.35`. The table should show `cat` with count `1`, and the message advances to `TODO 5`.

<details>
<summary>Optional hint</summary>
Start with an empty dictionary. For each item's `"label"`, set its count to `1` the first time you see it, or add `1` if it is already in the dictionary.
</details>

### TODO 5 · Export the inventory CSV (`inventory.py`)

To make the counts usable in spreadsheets, the app builds CSV text in memory. In `inventory_csv(counts)`, the header `category,count` and final `return` are already written. Replace `raise NotImplementedError(...)` with a loop over `counts` that writes one `[category, count]` row per entry using `writer.writerow`.

**Example:** `{"cup": 2, "dining table": 1}` produces a header row followed by `cup,2` and `dining table,1`. An empty dictionary produces only `category,count`.

- **Test:** `python -m unittest tests.test_lab.TestTodo5 -v`
- **Preview:** on **Chelsea the cat** at `0.35`, click **Download inventory CSV** and check that the file contains `category,count` and `cat,1`.

<details>
<summary>Optional hint</summary>
Iterate over key-value pairs in a dictionary using `.items()`, and pass a two-item list to `writer.writerow`.
</details>

---

## 5. Test and save your work

1. **Run the full test suite** in your second terminal and confirm it ends with `Ran 10 tests ... OK`:
   ```bash
   python -m unittest discover -s tests -v
   ```
2. **Check the model's limits.** Switch back to **Coffee break** and move the confidence slider from `0.20` to `1.00`. Notice what appears, disappears, or gets missed. Write 1–2 sentences explaining why a person should still review automated inventory counts. *(Optional: try **Upload** with a non-sensitive JPG or PNG under 5 MiB; uploads stay in memory.)*
3. **Commit and push to GitHub.** Open **Source Control** in the Codespaces left sidebar, click **`+`** beside `detector.py` and `inventory.py`, write a short commit message (for example, `Complete SnapInventory TODOs`), click **Commit**, then click **Sync Changes** (or **Push**).
4. **Verify your test run on GitHub.** Open the **Actions** tab on your forked repository (`https://github.com/<your-username>/SnapInventory/actions`). Click the latest **Tests** run and confirm it shows a green checkmark. If it fails, open the **unittest** log or download the `test-results` artifact at the bottom of the run summary to see what failed. You can also re-run it manually with **Run workflow**. Copy the URL of your green workflow run for submission.

---

## 6. Deploy your application

Deploying to **Streamlit Community Cloud** is a required step so anyone can open your app.

1. Confirm your fork `<your-username>/SnapInventory` is **Public** and has your pushed commit on `main`.
2. Go to [share.streamlit.io](https://share.streamlit.io/) and choose **Continue with GitHub**.
3. Click **Create app → Deploy a public app from GitHub**.
4. Select your fork, branch **`main`**, and main file **`app.py`**. Open **Advanced settings**, choose **Python 3.12**, and click **Deploy**.
5. Wait 2–4 minutes for packages to install, then open your `*.streamlit.app` link in a **private/incognito** window and test both sample photos and CSV download.

**If deployment is blocked by hosting or network issues:** keep `python -m streamlit run app.py` running in Codespaces, open the **Ports** tab, set port `8501` visibility to **Public** temporarily (or demo directly to your instructor/TA), and note the fallback in your submission.

**When you are completely done:** open [github.com/codespaces](https://github.com/codespaces), click **`...`** next to your Codespace, and choose **Stop codespace** so you do not use up your free monthly hours.

---

## 7. Submission

Before submitting, check that you have all five items ready:

- [ ] **GitHub profile:** your real name is set on your public GitHub profile.
- [ ] **Repository link:** public fork `https://github.com/<your-username>/SnapInventory` with your commits on `main`.
- [ ] **Automated tests:** link to a green **Tests** run in your fork's **Actions** tab (all 10 tests passing).
- [ ] **Live app:** working `*.streamlit.app` URL verified in an incognito window (or approved Codespaces fallback).
- [ ] **Observation:** 1–2 sentences on what the detector missed or got right and why human checking still matters.

---

## 8. Optional extension

*Only if you finish early and your deployed app is already working.*

Open `app.py` in Codespaces and personalize the app—for example, change `st.title("SnapInventory")` and the subtitle line to fit a specific inventory setting (such as a campus lab or bookstore) and add your name in a caption. Save, confirm `python -m unittest discover -s tests -v` still passes, and commit and push `app.py` to `main`. Within about a minute, both your GitHub Actions check and your live `*.streamlit.app` page will update automatically.

---

## If you get stuck

- **Missing package error:** run `python -m pip install -r requirements.txt` in the terminal and restart Streamlit.
- **Lost the preview tab:** open the **Ports** tab beside **Terminal** and click the globe icon for port `8501`.
- **Streamlit Cloud build fails:** open **Manage app → Logs** (bottom right) and verify Python `3.12` was chosen in **Advanced settings**.
- **Push fails:** check that you opened Codespaces from *your* fork (`<your-username>/SnapInventory`), not the class original.
