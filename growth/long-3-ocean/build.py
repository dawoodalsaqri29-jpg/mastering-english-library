#!/usr/bin/env python3
"""Long #3 'The Descent': lay the aligned narration lines on one timeline with zone cards,
quiz countdowns and NOAA sound slots; mix SFX + ocean ambience (no music); write timeline.json + mix.wav.
Each EN/AR event gets a visual key and a depth (metres) used by page.html."""
import json, os, subprocess, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
def sh(c):
    r = subprocess.run(c, shell=True, capture_output=True, text=True)
    if r.returncode: print(r.stderr[-1500:]); sys.exit(1)
    return r.stdout
lines = json.load(open('lines.json'))
TR = json.load(open('ar_subs.json'))
segs = {k: json.load(open(f'segs/{k}.json')) for k in ('en1', 'en2', 'en3', 'ar')}
def en_src(i):
    return ('en1', i) if i < 56 else ('en2', i - 56) if i < 90 else ('en3', i - 90)

ZONES = {'0': (0, 0), '1': (0, 0), '2': (0, 200), '3': (200, 1000), '4': (1000, 4000), '5': (4000, 6000), '6': (6000, 10935), '7': (10935, 0), '8': (0, 0)}
ZCARD = {'2': ('ZONE 1', 'SUNLIGHT', '0 – 200 m', 'منطقة الضوء'), '3': ('ZONE 2', 'TWILIGHT', '200 – 1,000 m', 'منطقة الشفق'),
         '4': ('ZONE 3', 'MIDNIGHT', '1,000 – 4,000 m', 'منطقة الظلام'), '5': ('ZONE 4', 'ABYSS', '4,000 – 6,000 m', 'الأعماق السحيقة'),
         '6': ('ZONE 5', 'HADAL', '6,000 – 11,000 m', 'الخنادق')}
def visual(t):
    s = t.lower()
    rules = [('widder', 'giantsquid'), ('fifteen times', 'snail'), ('isolated. glow', 'review'), ('legend. send', 'review'), ('back up', 'review'), ('challenger, sailed', 'challenger_ship'), ('very big squid', 'colossal'), ('1843, a famous', 'forbes'), ('four hundred years', 'greenland'), ('sound that travelled', 'sound'),
             ('eight thousand metres', 'trench'), ('twelve words', 'title'), ("let's go down", 'ship2'), ('gauge', 'gaugeintro'),
             ('quiz', 'gaugeintro'), ('we start in oman', 'humpback'), ('arabian sea. warm', 'humpback'), ('humpback', 'humpback'),
             ('whales', 'humpback'), ('genes', 'humpback'), ('isolated', 'humpback'), ('eighty-two', 'humpback'), ('endangered', 'humpback'),
             ('at night', 'glow1'), ('glow', 'glow2'), ('lighting', 'glow1'), ('noctiluca', 'glow2'), ('dark side', 'glow1'),
             ('dead zone', 'deadzone'), ('oxygen', 'deadzone'), ('struggling', 'glow1'), ('seventy thousand years. give', 'humpback'),
             ('light starts to die', 'deep1'), ('dark blue', 'deep1'), ('twilight zone', 'deep1'), ('forbes', 'forbes'), ('aegean', 'forbes'),
             ('bold prediction', 'forbes'), ('passed his line', 'deep1'), ('barreleye', 'barreleye'), ('vampire', 'vampire_live'),
             ('march 2025', 'colossal'), ('colossal', 'colossal'), ('sperm whale', 'colossal'), ('century', 'colossal'), ('baby', 'colossal'),
             ('invertebrate', 'colossal'), ('giant squid', 'giantsquid'), ('widder', 'giantsquid'), ('elusive', 'giantsquid'),
             ('spiral', 'spiral'), ('colony', 'spiral'), ('eerie', 'spiral'), ('more deep', 'deep2'), ('fifteen-metre', 'spiral'),
             ('legends come', 'deep3'), ('one thousand metres', 'deep3'), ('pitch-black', 'deep3'), ('bathysphere', 'bathy'),
             ('beebe', 'bathy'), ('anglerfish', 'angler2'), ('the male', 'angler3'), ('strangest stories', 'kraken'), ('kraken', 'kraken'),
             ('mile and a half', 'kraken'), ('legend', 'kraken'), ('close your eyes', 'sound'), ('bloop', 'sound'), ('monster', 'sound'),
             ('iceberg', 'sound'), ('julia', 'sound'), ('upsweep', 'sound'), ('shivers', 'sound'), ('icequake', 'sound'),
             ('legends are fun', 'deep4'), ('ocean floor', 'deep4'), ('challenger, sailed', 'challenger_ship'), ('pulled up', 'challenger_crew'),
             ('forbes was wrong', 'challenger_track'), ('abyss', 'deep4'), ('alvin', 'vent2'), ('tube worms', 'vent1'), ('whale dies', 'whalefall1'),
             ('new ocean species', 'rov'), ('uncharted', 'dumbo'), ('shark', 'greenland'), ('pontoppidan wrote', 'greenland'), ('deepest one', 'deep5'),
             ('trenches', 'deep5'), ('every ten metres', 'pressure'), ('pressure', 'pressure'), ('piccard', 'trieste_ship'), ('five hours', 'trieste'),
             ('everest', 'everest'), ('is there life', 'forbes'), ('small, pale fish', 'snail'), ('snailfish', 'snail'), ('fifteen times', 'snail'),
             ('out of this world', 'snail'), ('biotwang', 'sound'), ('eight thousand three hundred', 'snail'), ('back up', 'review'),
             ('isolated. glow', 'review'), ('legend. send', 'review'), ('back where we started', 'glow2'), ('not empty', 'glow1'), ('friend', 'glow2')]
    for k, v in rules:
        if k in s: return v
    return None
WORDS = {'isolated': 'isolated', 'say: the sea is glowing': 'glow', 'heaviest invertebrate': 'colossal', 'very hard to find or film': 'elusive',
         'in english: eerie': 'eerie', 'it is pitch-black': 'pitch-black', 'cannot prove, is a legend': 'legend', 'send shivers down your spine.': 'shivers',
         'has a name in english: the abyss': 'abyss', 'it is uncharted': 'uncharted', 'we call it crushing pressure': 'crushing', "it's out of this world": 'otw'}
FIX = {"don't say \"the sea is lighting\"": ['the sea is lighting', 'the sea is glowing'], 'not a very big squid': ['a very big squid', 'a COLOSSAL squid'],
       'not "more deep"': ['more deep', 'deeper'], 'this shark is about three hundred': ['This shark has 392 years.', 'This shark is 392 years old.']}
SOUND_BEFORE = {'in 1997, underwater': 'bloop', 'this one, called "julia"': 'julia', 'but this one, "upsweep"': 'upsweep'}
SOUND_AFTER = {'the "biotwang"': 'biotwang'}
DEPTH_AT = {'Two hundred metres. Blue': 200, 'We just passed his line': 600, 'six hundred metres filmed': 600, 'seven hundred and fifty-nine': 759,
            'One thousand metres.': 1000, 'nine hundred and twenty-three': 1000, 'Four thousand metres.': 4000, 'Six thousand metres.': 6000,
            'Almost five hours down': 10900, 'deepest point on Earth': 10935, 'small, pale fish': 8336, 'A snailfish.': 8336, 'Fifteen times deeper': 8336}
QUIZ_AFTER_AR = {4: 1, 8: 2, 12: 3, 15: 4, 18: 5}

t, ev, audio, sfx, cards = 0.6, [], [], [], []
PREV = [0]
ei = ai = 0; cur_zone = None; last_vis = 'colossal'
zone_lines = {}
for k, head, text in lines: zone_lines.setdefault(head.split('.')[0], []).append(k)
zcount = {z: 0 for z in zone_lines}
for k, head, text in lines:
    z = head.split('.')[0]
    if z != cur_zone:
        if z in ZCARD:
            cards.append({'k': 'zone', 'z': z, 'card': ZCARD[z], 's': round(t, 3), 'e': round(t + 2.6, 3)})
            sfx.append(('whoosh', t, .5)); sfx.append(('riser', t - 1.2, .25)); t += 2.8
        cur_zone = z
    d0, d1 = ZONES[z]; frac = zcount[z] / max(1, len(zone_lines[z]) - 1); zcount[z] += 1
    depth = d0 + (d1 - d0) * frac
    ov = None
    for key_, dv in DEPTH_AT.items():
        if key_ in text: ov = dv
    if z not in ('7', '8'): depth = max(depth, PREV[0])
    if ov is not None: depth = ov
    PREV[0] = depth
    low = text.lower()
    for key, snd in SOUND_BEFORE.items():
        if key in low:
            ev.append({'k': 'S', 'snd': snd, 's': round(t, 3), 'e': round(t + 6.5, 3), 'depth': depth, 'vis': 'sound'}); t += 7.0
    if k == 'E':
        f, i = en_src(ei); a, b = segs[f][i]; ei += 1; src = f'voice/{f}.mp3'
    else:
        a, b = segs['ar'][ai]; src = 'voice/ar.mp3'; ai += 1
    vis = visual(text) or last_vis; last_vis = vis
    e = {'k': k, 'text': text, 'tr': (TR[ei - 1] if k == 'E' else ''), 's': round(t, 3), 'e': round(t + b - a, 3), 'depth': round(depth), 'vis': vis, 'zone': z}
    for key, w in WORDS.items():
        if key in low and z != '7': e['word'] = w
    for key, fx in FIX.items():
        if key in low: e['fix'] = fx
    ev.append(e); audio.append((src, a, b, t))
    if e.get('word'): sfx.append(('chime', t + 0.2, .35))
    t += (b - a) + (0.35 if k == 'E' else 0.3)
    if text.startswith("Let's go down"):
        cards.append({'k': 'title', 's': round(t, 3), 'e': round(t + 3.2, 3)}); sfx.append(('title', t, .7)); t += 3.4
    for key, snd in SOUND_AFTER.items():
        if key in low:
            ev.append({'k': 'S', 'snd': snd, 's': round(t, 3), 'e': round(t + 6.0, 3), 'depth': depth, 'vis': 'sound'}); t += 6.4
    if k == 'A' and (ai - 1) in QUIZ_AFTER_AR:
        q = QUIZ_AFTER_AR[ai - 1]
        ev.append({'k': 'T', 'quiz': q, 's': round(t, 3), 'e': round(t + 3, 3), 'depth': depth, 'vis': vis})
        for s_ in range(3): sfx.append(('tick', t + s_, .8))
        sfx.append(('correct', t + 3, .45)); t += 3.3
TOTAL = round(t + 4.0, 2)
cards.append({'k': 'end', 's': round(t, 3), 'e': TOTAL})

# ---- audio mix
ins, flt = [], []
for n, (f, a, b, at) in enumerate(audio):
    ins.append(f'-ss {a:.3f} -to {b:.3f} -i {f}')
    flt.append(f'[{n}:a]aresample=48000,aformat=channel_layouts=stereo,afade=t=in:d=0.02,adelay={int(at*1000)}:all=1[a{n}]')
N = len(audio)
for j, (name, at, v) in enumerate(sfx):
    ins.append(f'-i sfx/{name}.wav')
    flt.append(f'[{N+j}:a]aresample=48000,aformat=channel_layouts=stereo,volume={v},adelay={int(max(0,at)*1000)}:all=1[s{j}]')
M = N + len(sfx)
snd_ev = [e for e in ev if e['k'] == 'S' and os.path.exists(f"sounds/{e['snd']}.wav")]
for j, e in enumerate(snd_ev):
    ins.append(f"-i sounds/{e['snd']}.wav")
    flt.append(f"[{M+j}:a]aresample=48000,aformat=channel_layouts=stereo,atrim=duration=6,afade=t=in:d=0.3,afade=t=out:st=5.4:d=0.6,adelay={int(e['s']*1000+200)}:all=1[n{j}]")
M2 = M + len(snd_ev)
ins.append('-stream_loop -1 -i sfx/ambience.wav')
flt.append(f'[{M2}:a]aresample=48000,aformat=channel_layouts=stereo,volume=0.0,atrim=duration={TOTAL},afade=t=in:d=2,afade=t=out:st={TOTAL-3}:d=3[amb]')
mix = ''.join(f'[a{n}]' for n in range(N)) + ''.join(f'[s{j}]' for j in range(len(sfx))) + ''.join(f'[n{j}]' for j in range(len(snd_ev))) + '[amb]'
flt.append(f'{mix}amix=inputs={M2+1}:normalize=0,apad,atrim=duration={TOTAL},loudnorm=I=-15:TP=-2:LRA=11,alimiter=limit=0.63:level=false[out]')
open('mix_filter.txt', 'w').write(';'.join(flt))
sh(f'ffmpeg -y -loglevel error {" ".join(ins)} -filter_complex_script mix_filter.txt -map "[out]" -ar 48000 mix.wav')
json.dump({'total': TOTAL, 'events': ev, 'cards': cards}, open('timeline.json', 'w'), ensure_ascii=False, indent=0)
print('total', TOTAL, f'= {int(TOTAL//60)}:{TOTAL%60:04.1f}', '| events', len(ev), '| sounds present', len(snd_ev), '| missing visuals', sorted({e['vis'] for e in ev}))
