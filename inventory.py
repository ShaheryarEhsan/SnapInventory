"""Student module (TODOs 3-5): filters raw detections by confidence, counts item categories, and exports an inventory CSV."""
import csv
import io


def filter_predictions(predictions, threshold):
    # TODO 3: Build a new list. Keep each whole prediction whose
    # confidence is at least threshold. Return the list in its original order.
    raise NotImplementedError("TODO 3 · Filter the predictions in inventory.py")


def count_labels(predictions):
    # TODO 4: Count how often each prediction's "label" appears.
    # Return a dictionary, for example {"cup": 2, "bottle": 1}.
    raise NotImplementedError("TODO 4 · Count each category in inventory.py")


def inventory_csv(counts):
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(["category", "count"])

    # TODO 5: Loop over the categories in counts. Use writer.writerow
    # to write one row containing the category and its count.
    raise NotImplementedError("TODO 5 · Export the inventory in inventory.py")

    return output.getvalue()