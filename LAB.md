# Your three-hour lab

Work in your own fork. Keep the app preview open beside the editor. When a test first passes, explain which input and return value made it pass.

| Time | Milestone |
| --- | --- |
| 00:00–00:20 | Inspect the coffee photo and decide what a useful inventory should count. |
| 00:20–00:40 | Create your GitHub account and profile README. |
| 00:40–01:00 | Fork, launch Codespaces and try Copilot Chat. |
| 01:00–01:10 | Explore the starter, open an issue and create a branch. |
| 01:10–02:00 | Complete the five small tasks below. |
| 02:00–02:20 | Test, review a pull request and merge it. |
| 02:20–02:45 | Deploy and check the public app. |
| 02:45–03:00 | Release, update your profile, submit and stop the Codespace. |

## Set up your workspace

1. On GitHub, verify your email. Create a **public** repository named exactly the same as your username and choose **Add a README file**. In that README, write two lines about what you study and what you are building. Commit on the website and visit your profile to see the result.
2. Complete the [Codespaces walkthrough](docs/CODESPACES.md). Come back here when you can see the coffee photo in one browser tab and the editor in the other.
3. In the editor, open **Chat** beside the files, sign in with GitHub and choose **Copilot Free** if prompted. Select **Ask** from the chat mode selector. Use one focused hint at a time. Skip paid trials and extra usage. The written hints work independently. [Copilot Free setup](https://docs.github.com/en/copilot/how-tos/manage-your-account/get-started-with-a-copilot-plan) · [Plan limits](https://docs.github.com/en/copilot/get-started/plans)
4. Check the account's **Settings → Billing and licensing** for remaining usage. GitHub documents 120 core-hours and 15 GB-month per month on personal Free. An hour on a 2-core machine uses two core-hours. Account eligibility, allowances and service availability can change. Leave paid usage off. [Codespaces billing](https://docs.github.com/en/billing/concepts/product-billing/github-codespaces)
5. On the GitHub page for **your fork**, open **Settings → General → Features** and enable **Issues** if absent. Open **Actions** and enable workflows if GitHub prompts. Create an issue titled **Count supported objects in a photo**. Describe one acceptance check in your own words. Note the issue number.
6. In a second Codespaces terminal, run the commands below. A **branch** keeps your work separate until you review it. Confirm that the active branch is `lab/inventory`.

```bash
git switch -c lab/inventory
git status -sb
python -m pytest -q
```

Five red task tests are expected in a fresh fork. If setup was interrupted and Python cannot find a package, run `python -m pip install -r requirements-dev.txt` in the Codespace and retry.

## Build the inventory · 50 minutes

Edit only the named function for each task. Replace its `raise NotImplementedError(...)` line with your own code. Save the file, run the named check and try the preview again. If prompted, choose **Rerun**. The status advances to the next unfinished step.

One raw prediction is a dictionary like `{"label": "cup", "confidence": 0.80, "box": [4, 6, 40, 50]}`. A box contains left, top, right and bottom pixel coordinates on the oriented photo. A prediction list may be empty. Read the **invented offline practice inputs** in [tests/practice_predictions.json](tests/practice_predictions.json). They're for tracing and tests only.

### 1. Prepare the detector · 5 min

**Edit** `detector.py → initialize_detector()`. The volunteer should be able to try several photos without repeatedly loading the weights. Your function obtains a ready detector from the supplied zero-argument helper. The app already reuses the successful result. **Example** — if the helper gives you detector A, the caller receives detector A.

**Hints** — ① Find the imported helper at the top of the file. ② Calling a function and naming a function are different operations. ③ What sends the result back to the caller?

**Ask Copilot** — “What is the difference between a function, a function call and its return value? Use a breakfast example.”

**Pass when** the caller receives the helper's detector. Run `python -m pytest -q -k todo1`.

### 2. Inspect the photo · 7 min

**Edit** `detector.py → detect_objects(model, photo)`. Send the actual decoded photo to the supplied detector's `predict` method. Return all its raw predictions. **Example** — if the detector finds a cup and a spoon, both dictionaries reach the caller, still in the same order.

**Hints** — ① The two parameters already hold the detector and photo. ② A method is a function belonging to an object. ③ Call the method with the photo and think about where its output goes.

**Ask Copilot** — “Explain method arguments and return values with a toy thermometer. Ask me which part matches my photo.”

**Pass when** the supplied detector receives that same photo and the caller receives its predictions. Run `python -m pytest -q -k todo2`.

### 3. Set the confidence cutoff · 10 min

**Edit** `inventory.py → filter_predictions(predictions, threshold)`. The volunteer wants to hide guesses below their chosen score. Return a new list of the original dictionaries in the same order. **Example** — scores 0.80, 0.49 and 0.50 with threshold 0.50 keep the first and third predictions. An empty input or no qualifying scores gives `[]`.

**Hints** — ① Start with an empty result. ② Visit each prediction and look up its confidence. ③ Include a score equal to the cutoff. Keep the original list intact so the slider can move down again.

**Ask Copilot** — “Quiz me on which of 0.49, 0.50 and 0.51 pass an inclusive cutoff of 0.50. Let me answer first.”

**Pass when** the exact cutoff survives and the source list stays intact. Run `python -m pytest -q -k todo3`. Real boxes should now appear on the example photo.

### 4. Count the retained objects · 15 min

**Edit** `inventory.py → count_labels(predictions)`. The same retained list that produced the boxes is handed to you. Return a dictionary mapping each label to its count. Let the supplied UI calculate object and category totals. **Example** — cup, bottle, cup gives `{"cup": 2, "bottle": 1}`. An empty list gives `{}`.

**Hints** — ① Trace the count after each label on paper. ② Decide what to store the first time a label appears. ③ On later visits increase its existing count. Finish visiting the whole list before returning.

**Ask Copilot** — “Help me trace a dictionary as I count red, blue, red tokens. Ask what it contains after each token.”

**Pass when** repeated labels contribute multiple objects but one category. Run `python -m pytest -q -k todo4`, then `python smoke.py`. Compare the table to the boxes. Raise the threshold to 1.00 on the sample to exercise the empty state.

### 5. Export a usable CSV · 13 min

**Edit** `inventory.py → inventory_csv(counts)`. The volunteer needs a file a spreadsheet can read. Return **text** with header `category,count` followed by one row per dictionary entry in its existing order. An empty inventory still has a header. **Example** — a category named `cup, small` with count 2 must read back as two fields: the full label and 2.

**Hints** — ① Use the imported `io.StringIO` as an in-memory text file. ② Give that stream to `csv.writer`. Its `writerow` method handles commas and quotes for you. ③ Write the header once, visit the dictionary's pairs, then obtain the text with the stream's `getvalue` method.

**Ask Copilot** — “Why does joining values with commas break some CSV files? Show a broken row and ask me to identify its fields.”

**Pass when** the download opens as two columns, preserves quoted names and supports an empty inventory. Run `python -m pytest -q -k todo5`.

## Review and merge · 20 minutes

1. Run the checks below. The full suite should pass. The smoke check runs the bundled weights on both sample photos. Copy the summary and detected categories for your PR.
2. At 0.35 compare the visible boxes, total, category counts and downloaded CSV. Raise the threshold to 1.00 on the coffee sample. Check the zero totals and header-only CSV. Select **Upload** and use a supplied PNG from the repository to verify the upload flow. You can download one from the `samples` folder on GitHub.
3. Run `git diff` and read your changes. Press `q` to exit the viewer. Commit a snapshot and push the branch to your fork:

```bash
python -m pytest -q
python smoke.py
git diff
git add detector.py inventory.py
git commit -m "Count objects in a photo and export the inventory"
git push -u origin lab/inventory
```

4. Open **Pull requests → New pull request**. A **pull request** (PR) lets you review a branch before merging. GitHub may initially select the class repository. Choose **compare across forks** if needed. Set **base repository = YOUR fork**, **base = main**, **head repository = YOUR fork**, **compare = lab/inventory**. Verify your username on **both** sides before creating the PR. The class repository receives no submissions.
5. In the PR, explain one decision, paste the test evidence and write `Closes #N` with your own issue number. Inspect **Files changed** and **Checks → Lab tests**. If a check fails, read the first failure, edit your branch, commit and push again. When green, use **Merge pull request → Confirm merge**. Self-review the diff or discuss it with a partner. A formal self-approval is unnecessary.

## Deploy and verify · 25 minutes

For the public class release, deploy your completed personal fork. During a private rehearsal, keep the preview private. If the repository owner has authorized a private Community Cloud deployment, the account with admin access can grant Streamlit access to the private repository and invite an approved viewer. Verify a private app while signed in as that viewer. Use the signed-out check below for a public app. [Connect GitHub](https://docs.streamlit.io/deploy/streamlit-community-cloud/get-started/connect-your-github-account) · [App sharing and visibility](https://docs.streamlit.io/deploy/streamlit-community-cloud/share-your-app)

1. Open [Streamlit Community Cloud](https://share.streamlit.io/). Create/sign in to a free Community Cloud account and connect your GitHub account. Use the workspace for your personal account.
2. Choose **Create app → Deploy a public app from GitHub** (or **Yup, I have an app**). Select **YOUR fork**, branch **main**, entry point **app.py**. Open **Advanced settings** and choose **Python 3.12**. The app needs no secrets or payment information. Deploy and wait for the dependency install and server startup. [Deployment guide](https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/deploy)
3. Open the resulting `https://…streamlit.app` in a private browser window. Try both samples at 0.35, check that changing the slider changes the boxes and totals together, and download the CSV. Use this address as your live URL. The Codespaces forwarded port is a development preview tied to a running editor environment.
4. If deployment fails, open **Manage app** at the lower right to inspect the build logs. Check fork, branch, filename, Python version and the first package error. If the page says the app is sleeping, wake it and wait. Free capacity and startup times vary. Corrections merged into the deployed branch trigger updates. [Logs, limits and hibernation](https://docs.streamlit.io/deploy/streamlit-community-cloud/manage-your-app)

**If class time runs short:** protect the 20-minute review and deployment slots. Demonstrate boxes and counts after TODO 4 in the preview. Finish TODO 5 and its test before tagging the complete product. If Copilot runs out, use the numbered hints. If quota, signup or hosting blocks you, trace the fixture with a partner and record which milestone is pending. Save your branch and test evidence when possible. Retry deployment later and add the public URL after you verify it. A preview-only submission is partial.

## Release and submit · 15 minutes

- In your fork, open **Releases → Draft a new release → Choose a tag**. Create `v1.0.0` targeting the merged **main**, describe the working features and paste the verified app URL. Publish the release.
- Set the repository **About → Website** field to the app URL. Edit the README in your username repository to link the app and project. On your profile choose **Customize your pins** and select the fork if available. If GitHub omits it from the picker, the profile README links still work.
- Ask a partner to check one count against the photo. If time permits, use their feedback for a small change in your own fork, review it, merge and verify the redeployed app.
- Open [your Codespaces](https://github.com/codespaces), choose the space's **… → Stop codespace**. Closing the browser tab can leave compute running. Storage can still count while stopped. Once all work is pushed and you no longer need the space, you can delete it.

**Submit**

- [ ] Your fork URL and your merged PR URL.
- [ ] Your verified live product URL (or an explicitly pending deployment).
- [ ] Full pytest summary and real-model smoke output.
- [ ] A short reflection naming one missed or questionable detection, how a threshold change affected your count, and what a person should verify.
- [ ] One hint or AI suggestion you used and how you checked it, or how you solved a task without AI.

**Beyond the class.** To contribute to another project, read its `CONTRIBUTING` guide and existing issues first. Reproduce a reported problem or identify a specific unclear instruction. Discuss the change with maintainers, make a focused patch, test it and follow their PR process. Keep classroom practice PRs within your own fork.
