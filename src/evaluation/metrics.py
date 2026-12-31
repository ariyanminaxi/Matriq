import logging


logger = logging.getLogger(__name__)
def calculate_metrics(predictions: list[str], labels: list[str]) -> dict:
    TP = 0; TN = 0; FP = 0; FN = 0
    if len(predictions) != len(labels):
        raise ValueError("Length Mismatch of predictions and labels")
    for pred, label in zip(predictions, labels):
        if pred in ('exact_duplicate', 'potential_match'):
            if label in ('duplicate', 'potential_match'):
                TP+=1
            else:
                FP+=1
        else:
            if label in ('duplicate', 'potential_match'):
                FN+=1
            else:
                TN+=1
    precision = TP / (TP + FP) if TP+FP != 0 else 0.0
    recall = TP / (TP + FN) if TP+FN != 0 else 0.0
    F1 = 2 * precision * recall / (precision + recall) if precision+recall !=0 else 0.0
    false_positive_rate = FP / (FP + TN) if FP+TN != 0 else 0.0
    
    logger.debug("True_Positive: %d, True_Negative: %d, False_Positive: %d, False_Negative: %d", TP, TN, FP, FN)

    return {
        'precision': precision,
        'recall': recall,
        'f1': F1,
        'false_positive_rate': false_positive_rate
    }