from typing import Any, Generator
from matplotlib import pyplot as plt

ROOT = 440

def make_harmonics(n: int) -> Generator[int, Any, None]:
    for i in range(1, n+1):
        yield ROOT * i

def adjust_to_octave(note: int) -> int:
    while not (ROOT <= note < ROOT*2):
        if note > ROOT:
            note /= 2
        else:
            note *= 2
    return note


def create_harmonic_octave(n_notes: int) -> list[int]:
    # raw notes in the octave
    octave_raw = map(adjust_to_octave, make_harmonics(int(n_notes*2)))

    # remove mults of roots
    octave_partial_raw = list(filter(lambda note: note / ROOT != 1, octave_raw))

    # remove repeats
    octave = [note for _, note in filter(lambda n_note: n_note[1] not in octave_partial_raw[:n_note[0]], enumerate(octave_partial_raw))]
    octave.sort()
    return [ROOT, *octave]

def create_even_octave(n_notes: int) -> Any:
    steps = [ROOT]
    while len(steps) < n_notes:
        steps.append(
            steps[len(steps)-1] * (2 ** (1/n_notes))
        )
    return steps

def create_graph(n_notes: int) -> None:
    harmonic = create_harmonic_octave(n_notes)
    log = create_even_octave(n_notes)
    xs = range(1, n_notes+1)
    plt.scatter(
        x=xs,
        y=harmonic
    )
    plt.scatter(
        x=xs,
        y=log,
        c="green"
    )

    for x, y in zip(xs, harmonic):
        ratio = (y/ROOT).as_integer_ratio()
        plt.annotate(
            f"{ratio[0]}/{ratio[1]}\n{FRAC_TO_INTERVAL_NAME.get(ratio, 'micro')}",
            xy=(x, y-30)
        )
    plt.show()

FRAC_TO_INTERVAL_NAME = {
    (1, 1): "unison",
    (2, 1): "octave",
    (3, 2): "perfect fifth",
    (4, 3): "perfect fourth",
    (5, 4): "major third",
    (6, 5): "minor third",
    (5, 3): "major sixth",
    (8, 5): "minor sixth",
    (9, 8): "major second",
    (16, 15): "minor second",
    (7, 4): "harmonic seventh",
}
# idea: tuner (specify freq or microtonal scale)
