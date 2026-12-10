"""Streamlit web interface for SnapInventory: handles photo input, runs the detection and inventory pipeline, and renders results."""
from pathlib import Path
import hashlib

import cv2
import streamlit as st

import detector
import inventory
from photos import decode_photo, draw_predictions

ROOT = Path(__file__).resolve().parent
SAMPLES = {"Coffee break": "coffee.png", "Chelsea the cat": "chelsea.png"}
st.set_page_config(page_title="SnapInventory", page_icon="📦", layout="wide")


@st.cache_resource(show_spinner=False)
def shared_detector():
    return detector.initialize_detector()


def predictions_for(photo, data):
    # Keep only the last prediction list in this browser session.
    key = hashlib.sha256(data).digest()
    previous = st.session_state.get("last_scan")
    if previous is None or previous[0] != key:
        with st.spinner("Inspecting the photo…"):
            raw = detector.detect_objects(shared_detector(), photo)
        st.session_state.last_scan = (key, raw)
    return st.session_state.last_scan[1]


def main():
    st.title("SnapInventory")
    st.write("Turn a photo into an inventory you can check and download.")

    with st.sidebar:
        st.header("Photo settings")
        source = st.radio("Photo source", ["Example", "Upload"], horizontal=True, key="source")
        if source == "Example":
            sample = st.selectbox("Example photo", SAMPLES.keys())
            try:
                data = (ROOT / "samples" / SAMPLES[sample]).read_bytes()
            except OSError:
                st.error("The example file is missing. Select Upload or restore the samples folder.")
                return
        else:
            upload = st.file_uploader("Choose a JPG or PNG", type=["jpg", "jpeg", "png"])
            data = upload.getvalue() if upload else None
        threshold = st.slider("Minimum confidence", 0.20, 1.00, 0.35, 0.05,
                              help="Keep detections scoring at least this value.")
        st.caption("Up to 5 MB and 8 million pixels per photo. Uploaded photos are not saved on the server. Choose a non-sensitive image.")
    if data is None:
        st.info("Choose a photo in the sidebar to begin.")
        return
    try:
        photo = decode_photo(data)
    except ValueError as error:
        st.error(str(error))
        return

    view, results = st.columns([3, 2], gap="large")
    with view:
        st.subheader("Photo inspection")
        picture = st.empty()
        preview = photo
    with results:
        st.subheader("Inventory")
        try:
            raw = predictions_for(photo, data)
            kept = inventory.filter_predictions(raw, threshold)
            preview = draw_predictions(photo, kept)
            counts = inventory.count_labels(kept)
            total, categories = st.columns(2)
            total.metric("Objects", sum(counts.values()))
            categories.metric("Categories", len(counts))
            if counts:
                st.dataframe([{"Category": label, "Count": count} for label, count in counts.items()],
                             hide_index=True, width="stretch")
            else:
                st.info("No objects met this confidence setting. Try lowering the slider or choosing another photo.")
            st.download_button("Download inventory CSV", inventory.inventory_csv(counts),
                               file_name="inventory.csv", mime="text/csv")
        except NotImplementedError as task:
            st.info(f"Lab in progress · {task}")
            st.caption("Open LAB.md and follow the matching numbered task.")
        except RuntimeError as error:
            st.error(str(error))
        except (cv2.error, OSError):
            st.error("The detector could not read its model. Restore the model folder and restart the app.")
    picture.image(preview, width="stretch")
    view.caption("Boxes show the category and confidence score for each detected object.")
    st.divider()
    st.caption("Predictions are estimates across 80 supported categories. Check overlapping objects, small items and missed detections before using the counts.")


if __name__ == "__main__":
    main()
