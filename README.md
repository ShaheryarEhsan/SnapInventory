# SnapInventory

**Visual Inventory Listing with Pretrained Object Detection** — a three-hour introductory AI product engineering lab for first-semester BS Artificial Intelligence students at SEECS, NUST.

In retail, warehousing, and facility audits, teams increasingly use computer vision to draft inventory lists directly from photographs rather than counting every item manually. In this lab, you will inspect a modular Python web application, complete the five core pipeline functions connecting a pretrained object detector (`NanoDet`) to an inventory table and CSV exporter, verify your work with automated behavioural tests, and deploy the finished app to the cloud.

**[Open the Lab Handout (`LAB.md`) →](LAB.md)**

## What You Need

- A modern web browser and a free [GitHub](https://github.com/) account.
- Everything runs in **GitHub Codespaces** and deploys to **Streamlit Community Cloud** — no local installation, webcam, API key, or paid plan is required.
- The pretrained CPU model (`model/nanodet.onnx`) and sample photographs (`samples/`) are bundled in this repository.

![The completed SnapInventory app detecting a cup and dining table in a sample photo and displaying a downloadable inventory summary.](docs/completed-example.png)
