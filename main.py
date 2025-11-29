import numpy as np

import pyaudio as pa
import octaves as octs

import search

from matplotlib import pyplot as plt

SAMPLE_RATE = 44_100

def wave_tone(frequencies: list[float], duration: float, overlay: bool, volume: float=1.0) -> None:
    wave_f = np.sin

    p = pa.PyAudio()
    stream = p.open(
        format=pa.paFloat32,
        channels=1,
        rate=SAMPLE_RATE,
        output=True
    )

    t = np.linspace(0, duration, int(SAMPLE_RATE * duration), endpoint=False)
    

    def make_wave(frequency: float) -> np.ndarray:
        wave = volume * wave_f(2 * np.pi * frequency * t)
        data = wave.astype(np.float32)
        return data


    waves = bytes()
    # add all waves together
    if overlay:
        merged = make_wave(0)
        for f in frequencies:
            merged += make_wave(f)
        
        waves = merged.tobytes()
    
    # add each wave to the end of the last one
    else:
        for f in frequencies:
            wave = make_wave(f)
            waves += wave.tobytes()
        
    stream.write(waves)

    stream.stop_stream()
    stream.close()
    p.terminate()

major_third = octs.create_harmonic_octave(3)

# for freq in major_third:
#     ratio = (freq/octs.ROOT).as_integer_ratio()
#     print(f"\tTarget: {freq} ({ratio[0]}/{ratio[1]})")
#     search.find_closest_tet_alternative(ratio)

n_harmonics = 7
n_tets = 12

data: list[int] = []
for n_notes in range(1, n_harmonics+1):
    harmonic_scale: list[int] = octs.create_harmonic_octave(n_notes)

    averages: dict[int, float] = search.find_best_tet_scale(harmonic_scale, 1, n_tets+1)

    # closest_tet: tuple[int, float] = min(averages.items(), key=lambda kv: kv[1])

    data.append([v for _, v in averages.items()])

fig, ax = plt.subplots()    
im = ax.imshow(np.array(data, dtype=np.float32), origin="lower")

ax.set_xlabel("N-Tet Chord, Exponential")
ax.set_xticks(range(n_tets))
ax.set_xticklabels(range(1, n_tets+1))

ax.set_ylabel("N-Note Harmoic Scale")
ax.set_yticks(range(n_harmonics))
ax.set_yticklabels(range(1, n_harmonics+1))

plt.show()