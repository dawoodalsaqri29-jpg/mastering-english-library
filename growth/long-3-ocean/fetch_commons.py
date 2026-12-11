#!/usr/bin/env python3
"""Download the picked Commons files slowly as standard-size thumbnails (Wikimedia rate-limits)."""
import hashlib, urllib.parse, subprocess, time, os, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
FILES = {
 'angler1':'Expl1855 (9734085633).jpg','angler2':'Lophiodes-hires.jpg','vampire_illus':'Vampyroteuthis infernalis dorsal view.jpg',
 'vampire_live':'MBNMS juvenile vampire squid (49041024167).jpg','goblin':'Goblin shark (Mitsukurina owstoni).jpg',
 'giantsquid':'Giant squid Ranheim.jpg','vent1':'Expl2366 - Flickr - NOAA Photo Library.jpg','vent2':'Expl1373 - Flickr - NOAA Photo Library.jpg',
 'vent3':'Chimney-hires.jpg','whalefall1':'Whalefall hires.jpg','whalefall2':'MBNMS Whale Fall Octopuses (49050941487).jpg',
 'whalefall3':'MBNMS Whale Fall at Davidson Seamount (49639154888).jpg','rov':'Deep Discoverer (51816198671).jpg',
 'trieste_ship':'Bathyscaphe Trieste with USS Lewis (DE-535) over the Marianas Trench, 23 January 1960 (NH 96797).jpg',
 'trieste':'Bathyscaphe Trieste.jpg','trieste_crew':'Bathyscaphe Trieste Piccard-Walsh.jpg','challenger_crew':'Challenger expedition.jpg',
 'challenger_track':'Track of H.M.S. Challenger Dec.r 1872 to May 1876 - UvA-BC OTM HB-KZL 62 04 07.jpg','challenger_ship':'Challenger H2017 82 2.jpg',
 'forbes':'Edward Forbes by TH Maguire.jpg','glow1':'Mareel - Bioluminescence in Norra Grundsund harbor 1.jpg','glow2':'Meeresleuchten auf Norderney 01.jpg',
 'greenland':'Somniosus microcephalus okeanos.jpg','dumbo':'Dumbo-hires.jpg','dumbo2':'Dumbo Octopus (49203817176).jpg',
 'gulper':'Eurypharynx pelecanoides.jpg','barreleye':'Barreleye-fish GoK.jpg','angler3':'Melanocetus johnsonii by NOAA.jpg',
 'vampire_illus2':'Vampyroteuthis illustration 2.jpg','goblin_old':'Mitsu.JPG','kraken':'Colossal octopus by Pierre Denys de Montfort.jpg',
 'humpback':'Humpback Whale underwater shot.jpg','ship1':'NOAA R337 Okeanos Explorer.jpg','ship2':'NOAA Ship Okeanos Explorer alongside NOAA photo.jpg',
}
UA = 'MasteringEnglishLibrary-video/1.0 (educational YouTube; contact via masteringenglishlibrary.com)'
for k, name in FILES.items():
    out = f'src/{k}.jpg'
    if os.path.exists(out) and os.path.getsize(out) > 20000: continue
    n = name.replace(' ', '_'); h = hashlib.md5(n.encode()).hexdigest(); q = urllib.parse.quote(n)
    for w in (1920, 1280):
        u = f'https://upload.wikimedia.org/wikipedia/commons/thumb/{h[0]}/{h[:2]}/{q}/{w}px-{q}'
        r = subprocess.run(['curl', '-s', '-A', UA, '-o', out, '-w', '%{http_code}', u], capture_output=True, text=True).stdout
        if r == '200': break
        if r == '400':   # original smaller than the thumb size: take the original
            u = f'https://upload.wikimedia.org/wikipedia/commons/{h[0]}/{h[:2]}/{q}'
            r = subprocess.run(['curl', '-s', '-A', UA, '-o', out, '-w', '%{http_code}', u], capture_output=True, text=True).stdout
            if r == '200': break
        time.sleep(20)
    print(k, r, flush=True)
    if r != '200' and os.path.exists(out): os.remove(out)
    time.sleep(10)
