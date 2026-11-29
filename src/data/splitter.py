import random
from typing import List, Dict
from collections import defaultdict
from .schema import DischargeRecord

def split_dataset(
    records: List[DischargeRecord], 
    seed: int, 
    ratios: Dict[str, float]
) -> Dict[str, List[DischargeRecord]]:
    """
    Split records deterministically by subject_id to prevent leakage.
    """
    random.seed(seed)
    
    subject_to_records = defaultdict(list)
    for r in records:
        subject_to_records[r.subject_id].append(r)
        
    subjects = sorted(list(subject_to_records.keys()))
    random.shuffle(subjects)
    
    total_ratio = sum(ratios.values())
    normalized_ratios = {k: v/total_ratio for k, v in ratios.items()}
    
    splits = {k: [] for k in ratios.keys()}
    
    n_subjects = len(subjects)
    current_idx = 0
    
    for split_name, ratio in normalized_ratios.items():
        count = int(n_subjects * ratio)
        split_subjects = subjects[current_idx:current_idx + count]
        
        for subj in split_subjects:
            splits[split_name].extend(subject_to_records[subj])
            
        current_idx += count
        
    if current_idx < n_subjects:
        for subj in subjects[current_idx:]:
            splits[list(ratios.keys())[0]].extend(subject_to_records[subj])
            
    return splits
