# Run SnapInventory in your browser

Allow 20 minutes for your first setup. Keep two tabs open once the app starts. One holds the editor and the other shows the photo inventory.

## 1. Open your copy on GitHub

Sign in to GitHub in the lab browser. Open the starter link your instructor shared. For class, choose **Fork**, select your own account as the owner, keep the default branch, and click **Create fork**. Check the name above the files. It should read **your-username / SnapInventory**.

**Rehearsing while the starter is private?** The owner can open a Codespace directly in this repository to preview the starter. An invited student should accept their GitHub invitation first. If the link gives a 404 or the fork option is unavailable, check which account is signed in and ask the instructor for access to the class copy. Keep the rehearsal repository private.

## 2. Create the Codespace

1. On your repository's **Code** page, select the green **Code** button and open the **Codespaces** tab.
2. Choose **Create codespace on main**. To choose the machine yourself, open the **…** menu on that tab, select **New with options**, choose branch **main** and **2-core**, then create it.
3. Wait for VS Code to open in your browser. The first launch installs Python packages automatically. You can read the files while setup finishes. In the left-hand **Explorer**, locate `app.py`, `detector.py` and `inventory.py`. [GitHub Codespaces quickstart](https://docs.github.com/en/codespaces/quickstart)

## 3. Launch the app

Open **Terminal → New Terminal** in the editor. On a narrow screen the menu is under **☰**. A terminal is the panel where you type commands. Run this command there and leave it running:

```bash
python -m streamlit run app.py
```

Select **Open in Browser** when the port notification appears. If you miss it, open **Ports** next to **Terminal** in the bottom panel. Find **8501**, hover over its forwarded address and select the globe icon. Keep port visibility **Private**. [Opening a forwarded port](https://docs.github.com/en/codespaces/developing-in-a-codespace/forwarding-ports-in-your-codespace)

**First-run checkpoint:** the new tab should show **SnapInventory**, the coffee photo and a message beginning **Lab in progress · TODO 1**. Your code will supply the counts during the lab.

## 4. Switch between editing and previewing

Return to the editor tab. Follow the lab guide to create your issue and branch before editing. Open the named Python file, change one task and press **Ctrl+S**. In the preview tab, select **Rerun** if prompted. When the guide gives you a Git or test command, use the **+** in the terminal panel to open a second terminal. The first terminal keeps serving the preview. [Continue the lab](../LAB.md#set-up-your-workspace)

## If something gets stuck

| What you see | What to do |
| --- | --- |
| `No module named streamlit` | Let first-time setup finish. If setup failed, run `python -m pip install -r requirements-dev.txt` in the editor terminal, then retry the launch command. |
| `File does not exist: app.py` | Run `pwd` and `ls`. If you changed folders, run `cd "$(git rev-parse --show-toplevel)"` in the repository and retry. You should see `app.py` in that folder. |
| Empty Ports panel or a preview that won't connect | Check that the first terminal still shows the running Streamlit server. In **Ports**, choose **Forward a Port**, enter **8501**, then open its address while signed in to GitHub. |
| Port 8501 is already in use | Open the existing forwarded port. To restart your app, press **Ctrl+C** in the terminal running Streamlit and repeat the launch command once. |
| Copilot is unavailable | Use the progressive hints in the lab guide. The editor and detector work independently of Copilot. |
| Codespaces reports a quota limit | Check the account's remaining allowance. Use the class fallback in the lab guide while access is unavailable. No paid upgrade is part of the assignment. |

## Stop and resume

Save your changes and push the branch when you reach the lab's commit step. On the Codespaces dashboard, find this workspace and choose **… → Stop codespace**. To resume, open the same workspace from the dashboard, wait for the editor, and start Streamlit again. Keeping one workspace avoids repeating setup. [Your Codespaces](https://github.com/codespaces)
