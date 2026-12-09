# SnapInventory

**Build a photo inventory in one three-hour ICT lab.** A volunteer is checking supplies after a campus event. Can a photo save them a first counting pass? Your app will mark the objects it recognizes, count them by category and export a CSV the volunteer can correct.

Start with the supplied coffee photo. Before running the model, write down what you would count. If it calls a saucer a bowl, who should make the final decision?

![Completed example showing two detections, a cup and a dining table, with the corresponding inventory](docs/completed-example.png)

*The completed lab running on a supplied photo. Your starter will show this photo with a task prompt until you connect the detector.*

## Start here

1. Create or sign in to your personal GitHub Free account. Open the class repository, choose **Fork → Create fork** and select your own account. Check that the repository name at the top begins with **your username**.
2. In your fork, choose **Code → Codespaces → Create codespace on main**. Use a 2-core machine. Wait for the setup terminal to finish installing Python packages.
3. Open **Terminal → New Terminal** in the browser editor and run:

   ```bash
   python -m streamlit run app.py
   ```

4. Choose **Open in Browser** on the port notification, or open **Ports → 8501 → globe icon**. You should see the coffee photo and a **Lab in progress** message naming TODO 1. Keep the preview private.
5. Follow the [lab guide](LAB.md) from the beginning for your profile, issue, branch, five Python tasks and release. The first full test run should show exactly five failures, one per task.

You need a browser, internet access and a free personal GitHub account with available Codespaces quota. The photos, model and labels come with the fork. Inference runs on the cloud CPU. You can complete every task with the written hints if Copilot is unavailable.

## What you own

| File | Your job |
| --- | --- |
| `detector.py` | Connect a decoded photo to the supplied detector. |
| `inventory.py` | Filter, count and export its predictions. |
| [tests/test_tasks.py](tests/test_tasks.py) | Read the examples and run the checks after each change. |
| `app.py`, `photos.py`, `vision.py`, `model/` | Supplied interface, image handling and inference. |

From the repository root, use a **second terminal** for checks while the preview is running:

```bash
python -m pytest -q
python smoke.py
```

The first command checks the Python contracts without downloading weights. The second runs the real model on two photos and becomes usable after TODO 4. Expected classes are **cup** and **cat** at 0.35. Review every estimate yourself. The detector knows [80 categories](model/labels.txt) and cannot identify individual products, brands or everything present.

## Sharing photos and results

Choose the examples or a non-sensitive JPG/PNG. The server decodes uploads in memory. The application writes no uploaded photos to disk and does not log their contents. A public deployment is accessible to other people. Keep faces, student IDs, private images, tokens and account details out of your uploads, commits, issues and Copilot prompts.

The [asset notices](THIRD_PARTY.md) cover the model, labels and example photos. The [MIT license](LICENSE) covers original lab material.

<details>
<summary>What was tested for this edition?</summary>

The completed tasks passed all 20 tests in a fresh Python 3.12.12 environment on Ubuntu 24.04 (WSL2, Intel i7-10750H). The CPU smoke check used about 127 MiB peak resident memory. A real browser loaded the Streamlit app, rejected a malformed upload, accepted the cat PNG and downloaded its CSV. The coffee sample at 0.35 produced one cup and one dining table. Look closely for the spoon the detector missed.

For model selection, both OpenCV Zoo FP32 models ran on each photo, with one warm-up and the median of five timed runs including input resizing, inference and postprocessing. OpenCV and OpenBLAS used one thread. NanoDet took 139 ms for the cat and 145 ms for the coffee (3,800,954 bytes). YOLOX took 512 ms and 560 ms respectively (35,858,002 bytes). These are measurements from one machine. Hosted performance varies.

The class distribution is the five-task starter. Codespaces creation, hosted Actions and public Community Cloud deployment still require a run on the published fork.

</details>