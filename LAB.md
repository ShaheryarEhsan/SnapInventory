# Lab · Count objects in a photo

Imagine you’re clearing a table after a campus event. Could a photo help you count what’s on it? In this lab, a pretrained model suggests objects. You’ll write the Python that turns its suggestions into an inventory someone can check.

You’ll edit **two files** and complete **five numbered TODOs**. Plan for about 50 minutes of coding in the three-hour session. The model, photos and app screen are ready to use.

## 1. Open your workspace

1. **Get a GitHub account.** If you already have one, sign in. Otherwise choose **Sign up**, enter your email, choose a username and password, and verify your email. A free personal account with available Codespaces hours is enough. Everything runs in the browser. [Open GitHub](https://github.com/)
2. **Make your copy.** Open the repository link your instructor gives you. Click **Fork → Create fork** and choose your username as the owner. You should see **your-username / SnapInventory** above the files. If you see a 404 or cannot fork the private class copy, sign in with the invited account and ask your instructor for access.
3. **Open the editor.** On your copy, click the green **Code** button, choose **Codespaces**, then **Create codespace on main**. A Codespace is a computer you use through a browser tab. Use the default 2-core option if offered. Wait for setup to finish installing packages.
4. **Start the app.** In the editor, choose **☰ → Terminal → New Terminal**. In the panel that opens, type the command below and press **Enter**. Leave it running.

   ```bash
   python -m streamlit run app.py
   ```

5. Click **Open in Browser** when the notification appears. If you miss it, open **Ports** beside **Terminal** and click the globe beside **8501**. You should have two tabs now: the editor and a preview with a coffee photo and a **TODO 1** message.

Look at the photo before coding. What can you count by eye? Write down two things you expect the model to find.

## 2. Complete the five TODOs

In the editor’s file list, open the file named in each task. Find the matching `# TODO` comment and replace the `raise NotImplementedError(...)` line with your Python. Keep the function name and indentation. After each change, press **Ctrl+S**, switch to the preview, and click **Rerun** if asked.

### TODO 1 · Get the detector

Open `detector.py` and find `initialize_detector()`. The supplied function `load_model` takes no arguments and gives you a detector. Call the function and return the detector it gives you. The app will reuse it for the next photo.

**Look for:** the preview advances to **TODO 2**.

### TODO 2 · Give it the photo

Stay in `detector.py`. In `detect_objects(model, photo)`, you already have the detector and the decoded photo. Call the detector’s `predict` method with that photo. Return the whole list it gives back. A method is a function you call on an object using a dot.

**Look for:** the preview advances to **TODO 3**. One entry in a prediction list looks like this:

```python
{"label": "cup", "confidence": 0.80, "box": [4, 6, 40, 50]}
```

Here, `label` is the model’s guess, `confidence` is its score from 0 to 1, and `box` tells the app where to draw.

### TODO 3 · Keep predictions above a cutoff

Open `inventory.py` and find `filter_predictions(predictions, threshold)`. Make an empty list. Loop through the predictions. If a prediction’s confidence is **greater than or equal to** the threshold, add that whole prediction to your list. Return the list after the loop.

**Try it on paper:** with scores `0.80, 0.49, 0.50` and a threshold of `0.50`, the first and third stay. If none qualify, return an empty list.

**Look for:** boxes appear on the coffee photo at **0.35**. Move the slider to **1.00** and they disappear. Set it back to **0.35**.

### TODO 4 · Count each kind of object

In `inventory.py`, find `count_labels(predictions)`. This function receives only the predictions you kept. Build a dictionary that uses each label as a key and the number of times you saw it as the value. What count should a label have the first time you see it? What happens the next time?

**Example:** the labels `cup, bottle, cup` should give `{"cup": 2, "bottle": 1}`. An empty list should give an empty dictionary.

**Look for:** choose **Chelsea the cat** at **0.35**. The inventory should show one cat. Compare the number of boxes with the object total.

### TODO 5 · Make a downloadable inventory

In `inventory.py`, find `inventory_csv(counts)`. The supplied code prepares the CSV, writes the header and returns the finished text. Add a loop in the marked gap. For each category in the dictionary, give `writer.writerow` a two-item list containing the category and its count.

**Look for:** click **Download inventory CSV** for the cat photo. Open the downloaded file. Its first row should read `category,count` and its second row `cat,1`. At a threshold of **1.00**, the sample should give you just the header.

## 3. Show what you made

1. Switch back to **Coffee break**. Can you spot anything the detector missed? Show a partner what happens when you move the slider. Write one sentence explaining why a person should check the count.
2. **Save your work to your fork.** In the editor’s left sidebar, open **Source Control** (the branching-line icon). Under **Changes**, click **+** beside each Python file you edited. Type a message such as `Finish my photo inventory`, click **Commit**, then **Sync Changes** or **Push**. Open your fork on GitHub and refresh to see the saved changes.
3. **Hand in** your fork link and your one-sentence observation. Show your running app with either supplied photo. If you try **Upload**, choose a non-sensitive JPG or PNG. The server processes it in memory.
4. **Stop your Codespace** when you finish. Find it on the dashboard and choose **… → Stop codespace** to save your free hours. Open the same space and rerun the launch command to resume later. [Your Codespaces](https://github.com/codespaces)

**Optional · Put your app online.** If your instructor asks you to share a public app, use your completed public fork. Sign in to Streamlit Community Cloud, connect GitHub, and choose **Create app** to deploy from your repository. Select your fork, branch **main**, file **app.py**, and **Python 3.12** in **Advanced settings**. Click **Deploy**. Open the resulting `streamlit.app` link in a signed-out window and try the coffee photo. For a private class rehearsal, use the Codespaces preview. [Streamlit Community Cloud](https://share.streamlit.io/)

**If you get stuck:** if Python reports a missing package after setup finishes, run `python -m pip install -r requirements.txt` in the terminal and start the app again. If you want a coding hint, open Copilot Chat in the editor, sign in with GitHub if asked, and choose **Ask** if available. Try “Help me trace the counts for cup, bottle, cup, one step at a time.” The handout works without Copilot or a paid plan.