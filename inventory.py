"""Student module (TODOs 3-5): filters detections by confidence, counts categories, and builds a CSV."""
import csv
import io


def filter_predictions(predictions, threshold):
    # TODO 3: Return a new list containing only predictions whose "confidence"
    # is at least threshold, in their original order, without modifying predictions.
    raise NotImplementedError("TODO 3 · Filter the predictions in inventory.py")


def count_labels(predictions):
    # TODO 4: Return a dictionary mapping each prediction's "label" to how many
    # times it appears, for example {"cup": 2, "bottle": 1}.
    raise NotImplementedError("TODO 4 · Count each category in inventory.py")


def inventory_csv(counts):
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(["category", "count"])

    # TODO 5: Write one [category, count] row for each entry in counts using
    # writer.writerow. Keep the supplied header above and return statement below.
    raise NotImplementedError("TODO 5 · Export the inventory in inventory.py")

    return output.getvalue()
