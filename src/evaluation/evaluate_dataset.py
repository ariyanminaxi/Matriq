
import logging, csv, time
from pathlib import Path
from src.matching.match_engine import run_matching
from src.evaluation.metrics import calculate_metrics

logger = logging.getLogger(__name__)
def load_records(path: Path) -> list[dict]:
    with open(path, 'r') as file1:
        raw_records = list(csv.DictReader(file1))
        for row in raw_records:
            for key in row.keys():
                if row[key].lower() in ("none", ""):
                    row[key] = None
            row['record_id'] = int(row.get('record_id'))
            row['diameter_mm'] = float(row.get('diameter_mm')) if row.get('diameter_mm') is not None else None
            row['length_mm'] = float(row.get('length_mm')) if row.get('length_mm') is not None else None
            row['thread_pitch_mm'] = float(row.get('thread_pitch_mm')) if row.get('thread_pitch_mm') is not None else None
    return raw_records

def dataset_loader(record_path: Path, label_path: Path):
    logger.info("Data Loaded!!! Records received")
    records = run_matching(load_records(record_path))
    time.sleep(1)
    logger.info("Labels noted!!!")
    with open(label_path, 'r') as file2:
        raw_label = list(csv.DictReader(file2))
        for label in raw_label:
            label['record_id_a'] = int(label.get('record_id_a'))
            label['record_id_b'] = int(label.get('record_id_b'))
        labels = raw_label
    time.sleep(1)
    predictions_, real_labels = generate_set(records, labels)
    metric_result = calculate_metrics(predictions_, real_labels)
    logger.info("Precision: %.2f, Recall: %.2f, F1: %.2f, False_Positive_rate: %.2f", metric_result['precision'], metric_result['recall'], metric_result['f1'], metric_result['false_positive_rate'])
    return  

def generate_set(records: list[dict], labels: list[dict]) -> tuple[list[str], list[str]]:
    predictions = []
    real_labels = []
    record_to_cat = {}
    for record in records:
        record_to_cat[(record['record_id_a'], record['record_id_b'])] = record['category']

    for label in labels:
        condition = (label['record_id_a'], label['record_id_b'])
        if record_to_cat.get(condition):
            predictions.append(record_to_cat.get(condition))
            real_labels.append(label['label'])
        elif record_to_cat.get(condition[::-1]):
            predictions.append(record_to_cat.get(condition[::-1]))
            real_labels.append(label['label'])
        else:
            predictions.append("specification_conflict")
            real_labels.append(label['label'])
    return (predictions, real_labels)

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    dataset_loader(Path(r"data/labelled/records.csv"), Path(r"data/labelled/pairs.csv"))