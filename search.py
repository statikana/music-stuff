import octaves as octs
from pprint import pprint

def find_closest_tet_alternative(ratio: tuple[int, int], min_n=5, max_n=30):
    target_freq = (ratio[0] / ratio[1]) * octs.ROOT
    for n in range(min_n, max_n+1):
        scale = octs.create_even_octave(n)

        min_diff = float("inf")
        min_index = 0

        for i, note in enumerate(scale):
            diff = abs(note - target_freq)
            if diff < min_diff:
                min_index = i
                min_diff = diff
        
        k = scale[min_index]
        diff = k - target_freq
        print(f"{n}-TET: note {min_index+1}\t({k:.2f}, {diff:.2f})")


def find_nearest_in_scale(target: float, scale: list[float]) -> float:
    min_diff = float("inf")
    nearest_value = float("inf")

    for n in scale:
        diff = abs(target-n)
        if diff < min_diff:
            min_diff = diff
            nearest_value = n
    
    return nearest_value
        

def find_best_tet_scale(base_scale: list[float], min_n: int, max_n: int) -> dict[int, float]:
    note_scores: dict[float, list[float]] = dict()

    for target_note in base_scale:
        note_scores[target_note] = []
        for n in range(min_n, max_n):
            even_scale = octs.create_even_octave(n)

            nearest = find_nearest_in_scale(target_note, even_scale)
    
            note_scores[target_note].append(abs(nearest - target_note))

    # 30 - 5 + 1 = 26 tets

    # maps TET-N to average
    tet_averages: dict[int, float] = dict()
    for n in range(max_n - min_n):
        total_diff = 0
        for estimations in note_scores.values():
            total_diff += estimations[n]
        tet_averages[n + min_n] = total_diff / len(note_scores)


    return tet_averages
