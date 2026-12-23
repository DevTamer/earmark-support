import math, struct, sys, wave, array
def render(path, seconds, chords, chord_len, rate=22050, melody=None):
    n = int(seconds * rate)
    out = array.array('h')
    two_pi = 2 * math.pi
    for i in range(n):
        t = i / rate
        idx = int(t // chord_len) % len(chords)
        local = (t % chord_len) / chord_len
        env = min(1.0, local * 6) * min(1.0, (1 - local) * 6)   # soft swell per chord
        s = 0.0
        for f in chords[idx]:
            s += math.sin(two_pi * f * t) * 0.18 + math.sin(two_pi * f * 2 * t) * 0.03
        if melody:
            m_idx = int(t // 0.5) % len(melody)
            m_local = (t % 0.5) / 0.5
            m_env = math.exp(-m_local * 4)
            s += math.sin(two_pi * melody[m_idx] * t) * 0.22 * m_env
        fade = min(1.0, t / 2.0, (seconds - t) / 3.0)
        out.append(int(max(-1, min(1, s * env * fade * 0.6)) * 32767))
    with wave.open(path, 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(rate); w.writeframes(out.tobytes())
C=[130.81,164.81,196.0]; Am=[110.0,130.81,164.81]; F=[87.31,110.0,130.81]; G=[98.0,123.47,146.83]
render("long.wav", 600, [C, Am, F, G], 8.0)
render("song.wav", 48, [C, G, Am, F], 4.0, melody=[523.25,587.33,659.25,783.99,659.25,587.33,523.25,392.0])
