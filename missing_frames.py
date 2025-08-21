from typing import List, Dict, Optional

def find_missing_ranges(frames: List[int]) -> Dict[str, object]:
    if not frames:
        return {"gaps": [], "longest_gap": None, "missing_count": 0}

    max_frame = 0
    for x in frames:
        if x > max_frame:
            max_frame = x

    present = set(frames)
    gaps = []
    longest_gap: Optional[List[int]] = None
    longest_size = 0
    missing_count = 0

    in_gap = False
    gap_start = None
    i = 1
    while i <= max_frame:
        if i not in present:
            if not in_gap:
                in_gap = True
                gap_start = i
        else:
            if in_gap:
                start = gap_start
                end = i - 1
                gaps.append([start, end])
                gap_len = end - start + 1
                missing_count += gap_len
                if gap_len > longest_size:
                    longest_size = gap_len
                    longest_gap = [start, end]
                in_gap = False
                gap_start = None
        i += 1

    if in_gap and gap_start is not None:
        start = gap_start
        end = max_frame
        gaps.append([start, end])
        gap_len = end - start + 1
        missing_count += gap_len
        if gap_len > longest_size:
            longest_size = gap_len
            longest_gap = [start, end]

    return {"gaps": gaps, "longest_gap": longest_gap, "missing_count": missing_count}
