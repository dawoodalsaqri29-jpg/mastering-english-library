# Voices (ElevenLabs eleven_v4, 1 take per chunk, voice_text/<chunk>.txt; 8,032 credits)

| Role | Voice | ID |
|---|---|---|
| Narrator | David - Deep - Cinematic - Documentary | rSLmFOTRq9g87aTxSUr6 |
| Wren | Lip - Sincere, Clear & Warm | DGqQmo441r9TwJq0migX |
| Maren | Blue - Commander with Grit | YGWwh1G8pUwWmJyCCpma |
| Kael | Aaron (young articulate British male) | 2fVImlKqij2VttE8KCt5 |
| The Long Night | Lord Nyx - Deep, Demonic Villain (+ pitch-down layer, reverb) | KjuWmOt9t4c5YfNrJTvn |
| The marsh voice ("Wren… come home") | Katie - Soft Whisper Voice (+ ghostly reverb) | jdrqQ2ZMWENd1cuRByWG |

One file per chapter and speaker (e.g. C4-MAREN holds all of Maren's lines in chapter 4, one line per paragraph).
scripts/process_voice.py slows the takes for learners with rubberband (narrator ×0.86, characters ×0.92, pitch kept)
and adds the Long Night effects; assemble2.py aligns every line inside its chunk (align.py, pause-based) and places it in story order.
