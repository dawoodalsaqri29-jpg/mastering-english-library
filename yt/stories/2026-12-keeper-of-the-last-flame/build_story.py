#!/usr/bin/env python3
"""Builds story.json for "The Keeper of the Last Flame" (lines, Arabic, shots, prompts, voice chunks)."""
import json

STYLE = ("Epic fantasy oil painting, cinematic composition, classic hand-painted storybook illustration, "
         "rich impasto brushwork, muted earth tones with warm golden light and deep shadows, volumetric fog "
         "and atmospheric depth, highly detailed, emotional, masterpiece")
NEG = "no text, no letters, no watermark, consistent character design"

BIBLE = {
    "wren": "Wren, a slim 17-year-old young man with messy curly dark-brown hair, light freckles and gentle hazel eyes, wearing a patched moss-green wool cloak over a plain brown tunic, a worn leather satchel across his chest, always carrying a small round brass lantern with a single cream-coloured beeswax candle inside",
    "maren": "Maren, a tall weathered woman of about 65 with a long silver braid, a pale scar across her left cheek and sharp grey eyes, wearing dented steel plate armour over a faded crimson cloak, a long straight sword at her hip",
    "kael": "Kael, a proud 22-year-old young man with long black hair tied back, sharp pale features and dark tired eyes, wearing a torn dark-blue coat with tarnished gold trim and a thin silver circlet with an empty socket where a jewel used to be",
    "shadow": "the Long Night, a vast living darkness of cold black mist with drifting shapes and pairs of burning white eyes, frost spreading wherever it touches (never a person)",
}
LOC = {
    "ashbrook": "Ashbrook, a tiny village of stone cottages with mossy roofs among soft green rolling hills in the north, chimney smoke, autumn trees; Wren's candle shop has a crooked chimney and a round window with one candle glowing in it",
    "marsh": "Greywater Marsh, endless black still water, dead silver trees, thick low fog and small floating pale-blue lights above the water",
    "highmere": "the ruins of Highmere, a once-great city of white stone towers now broken and overgrown with ivy, fallen statues of kings, an empty throne room with a cracked high window",
    "mountains": "the Frostspine Mountains, jagged snowy peaks, a narrow path above deep cliffs, howling wind and blowing snow",
    "icegate": "the Ice Gate, a colossal ancient gate carved from blue ice between two cliffs, a narrow stair climbing beyond it",
    "tower": "the Tower of Dawn, a slender ancient stone tower at the very top of the world above the clouds; inside, a vast round hall with a great crystal bowl holding the First Flame",
}
REFS = {"wren": "R1", "maren": "R2", "kael": "R3", "ashbrook": "R4"}

references = [
    {"id": "R1", "kind": "character", "of": "wren", "prompt": f"{STYLE}. Full-body character reference of {BIBLE['wren']}, standing calmly, front three-quarter view, whole figure visible from head to boots, holding the brass lantern, plain warm painted parchment background. {NEG}"},
    {"id": "R2", "kind": "character", "of": "maren", "prompt": f"{STYLE}. Full-body character reference of {BIBLE['maren']}, standing tall, front three-quarter view, whole figure visible from head to boots, plain warm painted parchment background. {NEG}"},
    {"id": "R3", "kind": "character", "of": "kael", "prompt": f"{STYLE}. Full-body character reference of {BIBLE['kael']}, standing, front three-quarter view, whole figure visible from head to boots, plain warm painted parchment background. {NEG}"},
    {"id": "R4", "kind": "location", "of": "ashbrook", "prompt": f"{STYLE}. Wide establishing shot of {LOC['ashbrook']}, late afternoon golden light, peaceful and cosy, no people. {NEG}"},
]

# id, shot, who, where, action/light/mood
SHOTS = [
    ("S01", "Medium shot inside a tiny candle shop", ["wren"], "ashbrook", "Wren carefully dips a row of cream beeswax candles into a pot of melted wax at a wooden workbench, shelves crowded with candles, warm firelight, small round window behind him, quiet and cosy"),
    ("S02", "Close exterior shot at night of the round window of the candle shop", [], "ashbrook", "a single cream beeswax candle glows warmly inside the round window of the stone cottage under the crooked chimney, deep blue night, faint stars, a little frost on the glass, tender and lonely"),
    ("S03", "Wide landscape shot at dusk", [], "ashbrook", "thin white frost and a low black mist creep slowly across the autumn fields toward the little village like a hungry animal, the stars faint and dim in a cold violet sky, ominous"),
    ("S04", "Medium shot from inside the doorway at night", ["wren", "maren"], "ashbrook", "Wren opens the wooden door of his candle shop holding his brass lantern and looks up nervously at Maren standing tall on the doorstep in the dark, cold wind, lantern light on their faces"),
    ("S05", "Close-up portrait lit by warm candlelight", ["maren"], "ashbrook", "Maren looks down intently with sharp grey eyes, the scar on her left cheek catching the light, inside the dim candle shop, serious and searching"),
    ("S06", "Close-up portrait lit by warm candlelight", ["wren"], "ashbrook", "Wren holds a cream beeswax candle in both hands and looks up nervously, freckles and hazel eyes catching the light, inside the dim candle shop, shy and afraid"),
    ("S07", "Wide interior shot", ["wren", "maren"], "ashbrook", "Maren and Wren sit facing each other beside a small stone hearth in the candle shop at night, Maren speaking gravely, Wren listening with wide eyes, candles everywhere, fire glow and deep shadows"),
    ("S08", "Epic wide shot", [], "tower", "the slender ancient stone Tower of Dawn rises alone above a sea of clouds on the highest peak at the top of the world, a weak fading golden glow at its top window, vast dim twilight sky, awe and sadness"),
    ("S09", "Wide shot at sunrise", ["wren", "maren"], "ashbrook", "small figures of Wren holding his glowing brass lantern and Maren walk away from the village along a winding dirt road into the hills, seen from behind, pale cold dawn light, the start of a long journey"),
    ("S10", "Wide shot", ["wren", "maren"], "marsh", "two small figures, Wren with his glowing lantern and Maren, walk along a narrow path through the marsh, fog so thick that their feet disappear, cold and eerie"),
    ("S11", "Wide magical shot", [], "marsh", "dozens of small floating pale-blue lights drift above the black mirror-still water between dead silver trees, reflected in the water, beautiful but wrong, hypnotic and dangerous"),
    ("S12", "Extreme close-up of a face", ["wren"], "marsh", "Wren's face in the fog, eyes glassy and entranced, tiny pale-blue lights reflected in his hazel eyes, lips slightly parted, as if hearing a beloved voice, eerie blue light"),
    ("S13", "Wide shot from behind", ["wren"], "marsh", "Wren walks slowly and alone toward the edge of the black water, as if in a trance, his lantern hanging low, pale-blue lights waiting above the water ahead of him, fog all around, dread"),
    ("S14", "Extreme close-up insert of an object", [], "marsh", "a small round brass lantern with a single cream beeswax candle inside, its tiny flame shrinking and shaking, almost going out, cold blue fog pressing against the glass, tension"),
    ("S15", "Medium shot", ["wren"], "marsh", "Wren stands with his eyes tightly closed, holding the brass lantern against his chest with both hands, its flame growing warm again, fog parting around him, a brave small moment"),
    ("S16", "Epic wide establishing shot", [], "highmere", "the broken white towers of the ruined city rise against a grey sky, ivy climbing the walls, fallen statues of kings in empty silent streets, melancholy and grand"),
    ("S17", "Wide interior shot", ["kael"], "highmere", "Kael sits alone on the steps below an empty stone throne in the ruined throne room, head low, pale light falling through the cracked high window, dust in the air, loneliness and grief"),
    ("S18", "Close-up insert", ["kael"], "highmere", "Kael's hands hold his thin silver circlet, his thumb touching the empty socket where a jewel used to be, torn dark-blue sleeve with tarnished gold trim, soft grey light, shame and sorrow"),
    ("S19", "Medium two-shot", ["wren", "kael"], "highmere", "Wren kneels in front of Kael, who sits on the throne room steps, and gently holds out his open hand to him, the lantern glowing between them, kind and brave"),
    ("S20", "Low-angle heroic medium shot", ["kael"], "highmere", "Kael stands up in the ruined throne room and lifts his father's old long sword from the stone floor, raising it with determination, a beam of light from the cracked window falling on the blade, rebirth"),
    ("S21", "Epic wide shot in a snowstorm", ["wren", "maren", "kael"], "mountains", "three small figures, Maren leading, Wren with his glowing lantern in the middle and Kael behind, struggle along a narrow path above a deep cliff, bent against howling wind and thick blowing snow"),
    ("S22", "Colossal epic wide shot", ["wren", "maren", "kael"], "icegate", "three tiny figures stand before the enormous gate of glowing blue ice towering between two cliffs, snow drifting down, overwhelming scale and awe"),
    ("S23", "Epic wide shot", ["wren", "maren", "kael"], "icegate", "the three companions turn in horror as behind them rises the Long Night, a vast living darkness of cold black mist with drifting shapes and dozens of pairs of burning white eyes, frost spreading across the snow toward them, terror"),
    ("S24", "Medium close-up", ["maren"], "icegate", "Maren draws her long straight sword and steps forward, her face calm and determined, snow blowing across her silver braid, darkness looming behind, resolve"),
    ("S25", "Medium close-up two-shot", ["wren", "maren"], "icegate", "Maren places her armoured hand on Wren's shoulder and smiles at him for the first time, tender and proud, tears in Wren's eyes, soft blue light from the ice gate, snow falling, farewell"),
    ("S26", "Epic wide shot from behind", ["maren"], "icegate", "Maren stands alone in front of the ice gate facing the vast darkness with burning white eyes, her sword raised high and catching the last light, her crimson cloak blowing, a tiny figure against the endless dark, silhouette, heroic sacrifice"),
    ("S27", "Quiet wide shot", [], "icegate", "silence after a battle: a single long straight sword stands upright in the fresh snow before the empty ice gate, a torn faded crimson cloak half buried beside it, the darkness gone, soft falling snow, grief and peace"),
    ("S28", "Medium shot", ["wren"], "icegate", "Wren climbs the narrow icy stair beyond the gate alone, tears running down his face, clutching his glowing brass lantern, wind and snow, heartbreak and courage"),
    ("S29", "Vast wide interior shot", ["wren", "kael"], "tower", "Wren walks alone across the vast dim round stone hall toward the great crystal bowl in the centre, carrying his lantern, while Kael stands guard in the tall open doorway behind him with his sword drawn, cold shadows, hushed and sacred"),
    ("S30", "Close-up insert", [], "tower", "a great bowl of clear crystal on a stone pedestal holding the First Flame, now no bigger than a dying coal, a faint red-gold ember glowing weakly, frost creeping over the crystal rim, darkness all around, fragile hope"),
    ("S31", "Dramatic wide shot", ["wren", "shadow"], "tower", "Wren stands small and alone in the round hall holding his little lantern, completely surrounded by the Long Night, a towering black mist with drifting shapes and many pairs of burning white eyes closing in from every side, frost on the floor, terrifying"),
    ("S32", "Cinematic close-up portrait, face on the right side of the frame", ["wren", "shadow"], "tower", "Wren's frightened face lit warmly from below by his small brass lantern, hazel eyes wet with tears, trembling but brave, behind him in the left half of the frame a wall of black mist with several pairs of burning white eyes"),
    ("S33", "Extreme close-up", ["wren"], "tower", "Wren's hand holds his mother's cream beeswax candle out of the open brass lantern and touches its small flame to the dying ember in the crystal bowl, the first spark of golden light leaping between them, sacred moment"),
    ("S34", "Epic wide shot", [], "tower", "a blinding explosion of golden light bursts from the top of the Tower of Dawn and pours across the world, over snowy mountains, a misty marsh, ruined white towers and green hills, the black mist shattering like glass into glowing shards, triumph and wonder"),
    ("S35", "Wide establishing shot at sunrise", [], "ashbrook", "a glorious warm sunrise over the village and the green hills, golden light flooding the valley, mist lifting from the fields, birds in the sky, peace and hope"),
    ("S36", "Medium shot", ["kael"], "highmere", "Kael, sleeves rolled up and sweating, carefully places a new white stone onto a broken wall among the ruins in warm morning sunlight, his father's sword leaning nearby, flowers growing between stones, quiet hope"),
    ("S37", "Close exterior shot at night of the round window of the candle shop", [], "ashbrook", "two cream beeswax candles glow side by side in the round window of the stone cottage under the crooked chimney, warm golden light, a starry night sky full of bright stars, peaceful and moving"),
]


def shot_prompt(sid, shot, who, where, action):
    parts = [STYLE + ".", shot + "."]
    for w in who:
        parts.append(BIBLE[w] + ".")
    parts.append(action + ".")
    parts.append("Setting: " + LOC[where] + ".")
    parts.append(NEG)
    return " ".join(parts)


REGEN = {
 "S23": "Epic wide shot from behind the three companions, seen small in the lower part of the frame with the glowing blue ice gate behind the camera lighting their backs",
 "S26": "Epic wide shot from behind, the blue ice gate glowing at the bottom left behind her",
}
shots = []
for sid, shot, who, where, action in SHOTS:
    refs = [REFS[w] for w in who if w in REFS]
    if where == "ashbrook" and not who and sid not in ("S02", "S37"):
        refs.append("R4")
    p = shot_prompt(sid, shot, who, where, action)
    if sid == "S37":  # two candles now: drop the "one candle" detail of the location bible, use S02 as reference
        p = p.replace(" with one candle glowing in it", "")
        refs = ["S02"]
    shots.append({"id": sid, "type": "image", "who": who, "where": where, "refs": refs, "prompt": p})

# ------------------------------------------------------------------ lines
# (speaker, section, text, tts, ar, shots, [subtitle parts])  — chunk = f"{block}-{speaker}"
L = []
def add(block, spk, text, ar=None, shots=None, tts=None, section="story", slide=None, parts=None, pause=0):
    L.append({"block": block, "spk": spk, "text": text, "tts": tts or text, "ar": ar, "shots": shots,
              "section": section, "slide": slide, "parts": parts, "pause": pause})

PAUSES = {"And it was dying.": 0.8, "And then… silence.": 2.2, "He did not look back. But he cried all the way up the mountain.": 1.2,
          "For one terrible second, nothing happened.": 1.2, "And the Long Night broke like glass.": 3.2,
          "It's the one that is afraid… and goes anyway.": 0, "It always uses the voice you miss the most.": 0.6,
          "Then I will walk with you. And this time, I will not run.": 0.6}

H = "HOOK"
add(H, "N", "The last flame in the world was dying.", "كانت آخرُ شعلةٍ في العالم تحتضر.", ["S30"], "[slowly, gravely] The last flame in the world was dying.", section="hook")
add(H, "SHADOW", "You are so small. Go home.", "أنت صغيرٌ جدًّا. عُدْ إلى بيتك.", ["S31"], "[whispering, cold and menacing] You are so small. [pause] Go home.", section="hook")
add(H, "MAREN", "Some gates must be held. Go, boy. Don't look back.", "بعضُ البوّابات لا بدّ أن تُحمى. اذهبْ يا فتى، ولا تنظرْ خلفك.", ["S26"], "[firm, low and steady] Some gates must be held. [urgent] Go, boy. Don't look back.", section="hook")
add(H, "KAEL", "My city fell because I ran. I will not run again.", "سقطتْ مدينتي لأنّني هربت. لن أهربَ مرّةً أخرى.", ["S20"], "[bitter, then fierce] My city fell because I ran. [determined] I will not run again.", section="hook")
add(H, "WREN", "I'm just a candle-maker…", "أنا مجرّدُ صانعِ شموع…", ["S32"], "[voice trembling, scared] I'm just a candle-maker…", section="hook")
add(H, "N", "But tonight, a candle-maker would decide the fate of every light in the world.", "لكنّ صانعَ شموعٍ سيقرّر الليلةَ مصيرَ كلِّ نورٍ في العالم.", ["S21", "S23"], "[building, epic] But tonight, a candle-maker would decide the fate of every light in the world.", section="hook", pause=1.2)

C = "C1"
add(C, "N", "The Keeper of the Last Flame.", section="title", slide="title", tts="[warmly, slowly] The Keeper of the Last Flame.")
add(C, "N", "Chapter one. A Small Light.", section="chapter", slide="chapter-1", tts="[softly] Chapter one. A Small Light.")
add(C, "N", "In the green hills of the north, there was a village called Ashbrook, where nothing exciting ever happened. And that was exactly how Wren liked it.", None, ["R4"],
    "[warm, storytelling] In the green hills of the north, there was a village called Ashbrook, where nothing exciting ever happened. [smiling] And that was exactly how Wren liked it.",
    parts=[("In the green hills of the north, there was a village called Ashbrook, where nothing exciting ever happened.", "في التلال الخضراء شمالًا، كانت هناك قريةٌ تُدعى آشبروك، لا يحدث فيها شيءٌ مثيرٌ أبدًا."),
           ("And that was exactly how Wren liked it.", "وهذا تمامًا ما كان يحبّه ويرن.")])
add(C, "N", "Wren was seventeen. He made candles in a tiny shop with a crooked chimney, and he was afraid of almost everything: deep water, tall trees, and strangers who asked too many questions.", None, ["S01"],
    parts=[("Wren was seventeen. He made candles in a tiny shop with a crooked chimney,", "كان ويرن في السابعة عشرة. يصنع الشموع في دكّانٍ صغيرٍ ذي مدخنةٍ مائلة،"),
           ("and he was afraid of almost everything: deep water, tall trees, and strangers who asked too many questions.", "وكان يخاف من كلّ شيءٍ تقريبًا: الماءِ العميق، والأشجارِ العالية، والغرباءِ كثيري الأسئلة.")])
add(C, "N", "Every night, he lit one special candle in his window. His mother had made it before she died, and she had told him: a small light is still a light.", None, ["S02"],
    "[tenderly] Every night, he lit one special candle in his window. His mother had made it before she died, and she had told him: [softly] a small light is still a light.",
    parts=[("Every night, he lit one special candle in his window.", "كلَّ ليلة، كان يُشعل شمعةً مميّزةً في نافذته."),
           ("His mother had made it before she died, and she had told him: a small light is still a light.", "صنعتْها أمُّه قبل أن تموت، وقالت له: النورُ الصغيرُ يبقى نورًا.")])
add(C, "N", "But that autumn, the nights grew longer. The stars grew faint. And the cold came early, creeping across the fields like a hungry animal.", None, ["S03"],
    "[darker, slowly] But that autumn, the nights grew longer. The stars grew faint. And the cold came early, creeping across the fields like a hungry animal.",
    parts=[("But that autumn, the nights grew longer. The stars grew faint.", "لكنْ في ذلك الخريف، طالتِ الليالي، وخفتتِ النجوم."),
           ("And the cold came early, creeping across the fields like a hungry animal.", "وجاء البردُ مبكّرًا، يزحفُ عبر الحقول كحيوانٍ جائع.")])
add(C, "N", "One evening, a stranger knocked on his door. She was old, with a silver braid, a scar across her cheek, and a sword that had seen too many battles.", None, ["S04"],
    "[mysterious] One evening, a stranger knocked on his door. She was old, with a silver braid, a scar across her cheek, and a sword that had seen too many battles.",
    parts=[("One evening, a stranger knocked on his door.", "وفي إحدى الأمسيات، طرقتْ بابَه امرأةٌ غريبة."),
           ("She was old, with a silver braid, a scar across her cheek, and a sword that had seen too many battles.", "كانت عجوزًا، بضفيرةٍ فضّيّة، وندبةٍ على خدّها، وسيفٍ شهدَ معاركَ كثيرة.")])
add(C, "MAREN", "Your candle. The one in the window. Who made it?", "شمعتُك... التي في النافذة. مَن صنعها؟", ["S05"], "[low, rough, searching] Your candle. [pause] The one in the window. Who made it?")
add(C, "WREN", "My… my mother. Why?", "أمّي... أمّي. لماذا؟", ["S06"], "[nervous, hesitant] My… my mother. [unsure] Why?")
add(C, "MAREN", "Because it's the only flame in this valley that the darkness hasn't touched.", "لأنّها الشعلةُ الوحيدةُ في هذا الوادي التي لم يمسَّها الظلام.", ["S05"], "[quietly, gravely] Because it's the only flame in this valley that the darkness hasn't touched.")
add(C, "N", "Her name was Maren, and she told him a story he did not want to hear.", "كان اسمُها مارين، وروتْ له قصّةً لم يُرِدْ أن يسمعَها.", ["S07"])
add(C, "N", "Far to the east, at the top of the world, stood the Tower of Dawn. Inside it burned the First Flame, the fire that gave light to every candle, every star and every sunrise.", None, ["S08"],
    "[with wonder] Far to the east, at the top of the world, stood the Tower of Dawn. Inside it burned the First Flame, the fire that gave light to every candle, every star and every sunrise.",
    parts=[("Far to the east, at the top of the world, stood the Tower of Dawn.", "بعيدًا في الشرق، عند قمّة العالم، كان يقف برجُ الفجر."),
           ("Inside it burned the First Flame, the fire that gave light to every candle, every star and every sunrise.", "وفي داخله تتّقدُ الشعلةُ الأولى، النارُ التي تمنحُ النورَ لكلّ شمعةٍ وكلّ نجمٍ وكلّ شروق.")])
add(C, "N", "And it was dying.", "وكانت تحتضر.", ["S30"], "[pause] [quietly] And it was dying.")
add(C, "MAREN", "When it goes out, the Long Night will cover everything. Forever. Unless someone carries a living flame to the tower and gives it back its strength.", None, ["S07"],
    "[grave, heavy] When it goes out, the Long Night will cover everything. [pause] Forever. [firm] Unless someone carries a living flame to the tower and gives it back its strength.",
    parts=[("When it goes out, the Long Night will cover everything. Forever.", "حين تنطفئ، سيغطّي الليلُ الطويلُ كلَّ شيء... إلى الأبد."),
           ("Unless someone carries a living flame to the tower and gives it back its strength.", "إلّا إذا حمل أحدٌ شعلةً حيّةً إلى البرج وأعاد إليها قوّتها.")])
add(C, "WREN", "Then find a hero. I make candles. I've never even left Ashbrook.", "إذنِ ابحثي عن بطل. أنا أصنعُ الشموع، ولم أغادرْ آشبروك قطّ.", ["S06"], "[anxious, almost pleading] Then find a hero. I make candles. [quieter] I've never even left Ashbrook.")
add(C, "MAREN", "Heroes have tried, boy. The darkness eats heroes. It has never been very good with candle-makers.", "لقد حاول الأبطالُ يا فتى. الظلامُ يلتهمُ الأبطال، لكنّه لم يُحسِنْ يومًا التعاملَ مع صانعي الشموع.", ["S05"],
    "[dry, knowing] Heroes have tried, boy. The darkness eats heroes. [a faint smile] It has never been very good with candle-makers.")
add(C, "N", "Wren didn't sleep that night. And in the morning, with his mother's lantern in his hand, he stepped onto the road for the first time in his life.", None, ["S09"],
    parts=[("Wren didn't sleep that night.", "لم ينمْ ويرن تلك الليلة."),
           ("And in the morning, with his mother's lantern in his hand, he stepped onto the road for the first time in his life.", "وفي الصباح، وفانوسُ أمّه في يده، خطا على الطريق لأوّل مرّةٍ في حياته.")])

C = "C2"
add(C, "N", "Chapter two. The Marsh of Whispers.", section="chapter", slide="chapter-2", tts="[softly] Chapter two. The Marsh of Whispers.")
add(C, "N", "The road took them east, into Greywater Marsh, where the fog was so thick that Wren could not see his own feet.", "قادهما الطريقُ شرقًا إلى مستنقع غرَيووتر، حيث كان الضبابُ كثيفًا حتّى إنّ ويرن لم يرَ قدميه.", ["S10"], "[hushed, eerie] The road took them east, into Greywater Marsh, where the fog was so thick that Wren could not see his own feet.")
add(C, "N", "Strange lights floated above the black water. Soft, beautiful… and wrong.", "أضواءٌ غريبةٌ طفتْ فوق الماء الأسود... ناعمة، جميلة... ومُريبة.", ["S11"], "[slowly, uneasy] Strange lights floated above the black water. Soft, beautiful… [ominous] and wrong.")
add(C, "SHADOW2", "Wren… come home, Wren… it's warm here…", "ويرن... عُدْ إلى البيت يا ويرن... الجوُّ دافئٌ هنا...", ["S12"], "[whispering, gentle and loving] Wren… [pause] come home, Wren… [softly] it's warm here…")
add(C, "N", "The voice sounded exactly like his mother's.", "كان الصوتُ يشبهُ صوتَ أمّه تمامًا.", ["S12"], "[quietly, chilling] The voice sounded exactly like his mother's.")
add(C, "N", "His feet began to move on their own, step by step, towards the dark water.", "بدأتْ قدماه تتحرّكان من تلقاء نفسيهما، خطوةً خطوة، نحو الماء المظلم.", ["S13"], "[tense, slow] His feet began to move on their own, step by step, towards the dark water.")
add(C, "MAREN", "Wren! Look at your lantern!", "ويرن! انظرْ إلى فانوسك!", ["S14"], "[shouting urgently] Wren! [shouting] Look at your lantern!")
add(C, "N", "The little flame was shaking, almost gone. And suddenly Wren understood: the lights were not real. The darkness was lying to him.", None, ["S14"],
    "[urgent] The little flame was shaking, almost gone. [realisation] And suddenly Wren understood: the lights were not real. The darkness was lying to him.",
    parts=[("The little flame was shaking, almost gone.", "كانت الشعلةُ الصغيرةُ ترتجف، وتكادُ تنطفئ."),
           ("And suddenly Wren understood: the lights were not real. The darkness was lying to him.", "وفجأةً فهمَ ويرن: تلك الأضواءُ ليست حقيقيّة. الظلامُ كان يكذبُ عليه.")])
add(C, "N", "He closed his eyes, held the lantern against his chest, and walked back to the path.", "أغمضَ عينيه، وضمَّ الفانوسَ إلى صدره، وعاد إلى الطريق.", ["S15"], "[steady, relieved] He closed his eyes, held the lantern against his chest, and walked back to the path.")
add(C, "MAREN", "Good. Most grown men don't come back from that.", "أحسنت. معظمُ الرجال البالغين لا يعودون من ذلك.", ["S10"], "[quietly impressed] Good. Most grown men don't come back from that.")
add(C, "WREN", "It used her voice.", "لقد استخدمَ صوتَها.", ["S15"], "[voice breaking] It used her voice.")
add(C, "MAREN", "It always uses the voice you miss the most.", "إنّه يستخدمُ دائمًا الصوتَ الذي تشتاقُ إليه أكثر.", ["S10"], "[softly, sadly] It always uses the voice you miss the most.")

C = "C3"
add(C, "N", "Chapter three. The Prince of Ashes.", section="chapter", slide="chapter-3", tts="[softly] Chapter three. The Prince of Ashes.")
add(C, "N", "On the fifth day, they reached Highmere, once the greatest city in the north. Now its white towers were broken, and its streets were full of silence.", None, ["S16"],
    "[solemn] On the fifth day, they reached Highmere, once the greatest city in the north. Now its white towers were broken, and its streets were full of silence.",
    parts=[("On the fifth day, they reached Highmere, once the greatest city in the north.", "في اليوم الخامس، وصلا إلى هايمير، التي كانت يومًا أعظمَ مدن الشمال."),
           ("Now its white towers were broken, and its streets were full of silence.", "أمّا الآن فأبراجُها البيضاءُ محطّمة، وشوارعُها يملؤها الصمت.")])
add(C, "N", "In the ruined throne room, they found a young man sitting alone. He wore a fine blue coat and a silver crown with an empty space where a jewel had been.", None, ["S17"],
    parts=[("In the ruined throne room, they found a young man sitting alone.", "وفي قاعة العرش المهدّمة، وجدا شابًّا يجلسُ وحيدًا."),
           ("He wore a fine blue coat and a silver crown with an empty space where a jewel had been.", "كان يرتدي معطفًا أزرقَ فاخرًا، وتاجًا فضّيًّا فيه فراغٌ حيث كانت جوهرة.")])
add(C, "KAEL", "Turn back. There is nothing here but ghosts. I should know. I'm the last one.", "ارجعا. لا شيءَ هنا سوى الأشباح. وأنا أعرفُ ذلك... فأنا آخرُهم.", ["S17"], "[cold, tired] Turn back. There is nothing here but ghosts. [bitter laugh] I should know. [quietly] I'm the last one.")
add(C, "N", "His name was Kael. When the darkness came to Highmere, his people had begged him to stay and fight. Instead, he had run.", None, ["S16"],
    parts=[("His name was Kael. When the darkness came to Highmere,", "كان اسمُه كايل. حين جاء الظلامُ إلى هايمير،"),
           ("his people had begged him to stay and fight. Instead, he had run.", "توسّل إليه شعبُه أن يبقى ويقاتل. لكنّه هرب.")])
add(C, "KAEL", "I was supposed to be their king. And I left them.", "كان يُفترضُ أن أكونَ ملكَهم... فتركتُهم.", ["S18"], "[voice breaking, ashamed] I was supposed to be their king. [pause] And I left them.")
add(C, "N", "Wren looked at the broken prince, and something brave and gentle woke up inside him.", "نظر ويرن إلى الأمير المنكسر، فاستيقظ في داخله شيءٌ شجاعٌ ولطيف.", ["S19"], "[warmly] Wren looked at the broken prince, and something brave and gentle woke up inside him.")
add(C, "WREN", "I was afraid too. I still am. But you can't change what you did. You can only decide what you do now.", None, ["S19"],
    "[gently, sincere] I was afraid too. [small laugh] I still am. [firmer] But you can't change what you did. You can only decide what you do now.",
    parts=[("I was afraid too. I still am.", "أنا أيضًا كنتُ خائفًا... وما زلت."),
           ("But you can't change what you did. You can only decide what you do now.", "لكنّك لا تستطيعُ تغييرَ ما فعلت. يمكنك فقط أن تقرّرَ ما ستفعلُه الآن.")])
add(C, "N", "For a long moment, Kael said nothing. Then he stood up and picked up his father's sword.", "للحظةٍ طويلة، لم يقلْ كايل شيئًا. ثمّ نهض، والتقطَ سيفَ أبيه.", ["S20"], "[pause] For a long moment, Kael said nothing. [rising] Then he stood up and picked up his father's sword.")
add(C, "KAEL", "Then I will walk with you. And this time, I will not run.", "إذن سأمضي معكما. وهذه المرّة... لن أهرب.", ["S20"], "[resolute, proud] Then I will walk with you. [firm] And this time, I will not run.")

C = "C4"
add(C, "N", "Chapter four. The Ice Gate.", section="chapter", slide="chapter-4", tts="[softly] Chapter four. The Ice Gate.")
add(C, "N", "The mountains were the hardest part. The wind screamed like an army, and the snow tried to bury them alive.", "كانت الجبالُ أصعبَ ما في الرحلة. صرختِ الريحُ كجيش، وحاول الثلجُ أن يدفنَهم أحياء.", ["S21"], "[intense] The mountains were the hardest part. The wind screamed like an army, and the snow tried to bury them alive.")
add(C, "N", "At last they came to the Ice Gate, the only way to the tower. But the darkness had followed them, and now it rose behind them: a wall of cold black shadow, full of shapes with burning white eyes.", None, ["S22", "S23"],
    "[awed] At last they came to the Ice Gate, the only way to the tower. [ominous, low] But the darkness had followed them, and now it rose behind them: a wall of cold black shadow, full of shapes with burning white eyes.",
    parts=[("At last they came to the Ice Gate, the only way to the tower.", "وأخيرًا بلغوا بوّابةَ الجليد، الطريقَ الوحيدَ إلى البرج."),
           ("But the darkness had followed them, and now it rose behind them:", "لكنّ الظلامَ كان قد تبعهم، وها هو يرتفعُ خلفهم:"),
           ("a wall of cold black shadow, full of shapes with burning white eyes.", "جدارٌ من ظلٍّ أسودَ بارد، مليءٌ بأشكالٍ ذاتِ عيونٍ بيضاءَ متّقدة.")])
add(C, "MAREN", "Kael. Take the boy and go.", "كايل. خُذِ الفتى واذهب.", ["S24"], "[calm, commanding] Kael. [pause] Take the boy and go.")
add(C, "KAEL", "We won't leave you!", "لن نتركَكِ!", ["S23"], "[shouting desperately] We won't leave you!")
add(C, "MAREN", "Listen to me. I have been walking towards this fight for forty years. Some gates must be held. This one is mine.", None, ["S24"],
    "[steady, low] Listen to me. I have been walking towards this fight for forty years. [firm] Some gates must be held. [quietly proud] This one is mine.",
    parts=[("Listen to me. I have been walking towards this fight for forty years.", "اسمعني. أنا أمشي نحو هذه المعركة منذ أربعين عامًا."),
           ("Some gates must be held. This one is mine.", "بعضُ البوّابات لا بدّ أن تُحمى. وهذه بوّابتي.")])
add(C, "N", "She turned to Wren, and for the first time, she smiled.", "التفتتْ إلى ويرن، وللمرّة الأولى... ابتسمت.", ["S25"], "[tender] She turned to Wren, and for the first time, [softly] she smiled.")
add(C, "MAREN", "Your mother was right, you know. A small light is still a light. Now go. And don't look back.", None, ["S25"],
    "[tender, smiling, voice slightly breaking] Your mother was right, you know. A small light is still a light. [firm, urgent] Now go. And don't look back.",
    parts=[("Your mother was right, you know. A small light is still a light.", "كانت أمُّك محقّة، أتعلم؟ النورُ الصغيرُ يبقى نورًا."),
           ("Now go. And don't look back.", "والآن اذهبْ... ولا تنظرْ خلفك.")])
add(C, "N", "Wren ran. Behind him, he heard the ring of steel, and Maren's voice, loud and fearless, shouting into the dark.", None, ["S26"],
    "[urgent, intense] Wren ran. Behind him, he heard the ring of steel, and Maren's voice, loud and fearless, shouting into the dark.",
    parts=[("Wren ran. Behind him, he heard the ring of steel,", "ركضَ ويرن. وخلفه سمعَ رنينَ الفولاذ،"),
           ("and Maren's voice, loud and fearless, shouting into the dark.", "وصوتَ مارين، عاليًا لا يعرفُ الخوف، يصرخُ في وجه الظلام.")])
add(C, "N", "And then… silence.", "ثمّ... صمت.", ["S27"], "[long pause] [whispering] And then… [pause] silence.")
add(C, "N", "He did not look back. But he cried all the way up the mountain.", "لم ينظرْ خلفه. لكنّه بكى طوالَ صعوده الجبل.", ["S28"], "[sad, slow, emotional] He did not look back. But he cried all the way up the mountain.")

C = "C5"
add(C, "N", "Chapter five. The First Flame.", section="chapter", slide="chapter-5", tts="[softly] Chapter five. The First Flame.")
add(C, "N", "The Tower of Dawn stood at the very top of the world. Inside, in a great bowl of crystal, the First Flame was no bigger than a dying coal.", None, ["S08", "S30"],
    "[hushed, awed] The Tower of Dawn stood at the very top of the world. Inside, in a great bowl of crystal, the First Flame was no bigger than a dying coal.",
    parts=[("The Tower of Dawn stood at the very top of the world.", "كان برجُ الفجر قائمًا عند قمّة العالم تمامًا."),
           ("Inside, in a great bowl of crystal, the First Flame was no bigger than a dying coal.", "وفي داخله، في وعاءٍ كبيرٍ من البلّور، لم تكنِ الشعلةُ الأولى أكبرَ من جمرةٍ تحتضر.")])
add(C, "N", "Kael held the door. Wren walked in alone.", "وقف كايل يحرسُ الباب، ودخل ويرن وحده.", ["S29"], "[quiet, tense] Kael held the door. Wren walked in alone.")
add(C, "N", "And the darkness was waiting for him.", "وكان الظلامُ في انتظاره.", ["S31"], "[ominous, low] And the darkness was waiting for him.")
add(C, "SHADOW", "Look at you. A candle-maker. You are so small. Your friend is gone. Your mother is gone. Go home, little light. Let it end.", None, ["S31"],
    "[whispering, cold, mocking] Look at you. A candle-maker. You are so small. [cruel] Your friend is gone. Your mother is gone. [softly menacing] Go home, little light. Let it end.",
    parts=[("Look at you. A candle-maker. You are so small.", "انظرْ إلى نفسك. صانعُ شموع. أنت صغيرٌ جدًّا."),
           ("Your friend is gone. Your mother is gone.", "صديقتُك رحلت. وأمُّك رحلت."),
           ("Go home, little light. Let it end.", "عُدْ إلى بيتك أيّها النورُ الصغير. دَعْها تنتهي.")])
add(C, "N", "Wren's hands were shaking. His lantern was flickering. Every part of him wanted to run.", "كانت يدا ويرن ترتجفان، وفانوسُه يرتعش، وكلُّ ذرّةٍ فيه أرادتْ أن تهرب.", ["S32"], "[tense, slow] Wren's hands were shaking. His lantern was flickering. Every part of him wanted to run.")
add(C, "WREN", "You're right. I am small.", "أنت محقّ. أنا صغير.", ["S32"], "[trembling, quiet] You're right. [pause] I am small.")
add(C, "WREN", "But a small light… is still a light.", "لكنّ النورَ الصغير... يبقى نورًا.", ["S32"], "[steady, growing brave] But a small light… [firm] is still a light.")
add(C, "N", "He opened the lantern and held his mother's candle to the dying fire.", "فتحَ الفانوس، وقرّبَ شمعةَ أمّه من النار المحتضرة.", ["S33"], "[slowly, reverent] He opened the lantern and held his mother's candle to the dying fire.")
add(C, "N", "For one terrible second, nothing happened.", "ولثانيةٍ واحدةٍ مخيفة... لم يحدثْ شيء.", ["S30"], "[whispering, suspense] For one terrible second, [pause] nothing happened.")
add(C, "N", "Then the flame caught. It grew. It roared. Golden light exploded through the tower, out across the mountains, the marsh, the ruined city and the quiet hills of Ashbrook.", None, ["S33", "S34"],
    "[rising, triumphant] Then the flame caught. It grew. [louder] It roared. [epic] Golden light exploded through the tower, out across the mountains, the marsh, the ruined city and the quiet hills of Ashbrook.",
    parts=[("Then the flame caught. It grew. It roared.", "ثمّ اشتعلتِ الشعلة. كبرت. وزأرت."),
           ("Golden light exploded through the tower, out across the mountains,", "وانفجر نورٌ ذهبيٌّ في البرج، وامتدَّ عبر الجبال،"),
           ("the marsh, the ruined city and the quiet hills of Ashbrook.", "والمستنقع، والمدينةِ المهدّمة، وتلالِ آشبروك الهادئة.")])
add(C, "N", "And the Long Night broke like glass.", "وتحطّم الليلُ الطويلُ كالزجاج.", ["S34"], "[triumphant, powerful] And the Long Night broke like glass.")

C = "EP"
add(C, "N", "Epilogue. Home.", section="chapter", slide="chapter-6", tts="[softly, warmly] Epilogue. Home.")
add(C, "N", "The sun rose that morning, warmer than anyone could remember.", "أشرقتِ الشمسُ ذلك الصباح، أدفأَ من أيّ شروقٍ يتذكّره أحد.", ["S35"], "[warm, peaceful] The sun rose that morning, warmer than anyone could remember.")
add(C, "N", "Kael went back to Highmere, and he began to rebuild it, stone by stone.", "عاد كايل إلى هايمير، وبدأ يُعيدُ بناءها حجرًا فوق حجر.", ["S36"])
add(C, "N", "And Wren went home to his little shop with the crooked chimney.", "وعاد ويرن إلى دكّانه الصغير ذي المدخنة المائلة.", ["R4"], "[gently] And Wren went home to his little shop with the crooked chimney.")
add(C, "N", "But every night after that, he lit two candles in his window. One for his mother. And one for an old woman with a silver braid, who held the gate so that a small light could reach the top of the world.", None, ["S37"],
    "[tender, emotional] But every night after that, he lit two candles in his window. One for his mother. [pause] And one for an old woman with a silver braid, who held the gate so that a small light could reach the top of the world.",
    parts=[("But every night after that, he lit two candles in his window. One for his mother.", "لكنّه منذ ذلك الحين، كان يُشعلُ كلَّ ليلةٍ شمعتين في نافذته. واحدةً لأمّه."),
           ("And one for an old woman with a silver braid,", "وأخرى لامرأةٍ عجوزٍ ذاتِ ضفيرةٍ فضّيّة،"),
           ("who held the gate so that a small light could reach the top of the world.", "حمتِ البوّابة، كي يصلَ نورٌ صغيرٌ إلى قمّة العالم.")])
add(C, "N", "Because sometimes the bravest heart in the story isn't the strongest one. It's the one that is afraid… and goes anyway.", None, ["S25", "S37"],
    "[softly, wise, slow] Because sometimes the bravest heart in the story isn't the strongest one. [pause] It's the one that is afraid… [warmly] and goes anyway.",
    parts=[("Because sometimes the bravest heart in the story isn't the strongest one.", "لأنّ أشجعَ قلبٍ في الحكاية ليس دائمًا أقواها."),
           ("It's the one that is afraid… and goes anyway.", "بل هو القلبُ الذي يخاف... ويمضي رغم ذلك.")])

C = "WORDS"
add(C, "N", "Five words from the story.", section="words", slide="words-intro", tts="[warm, teacher-like] Now, five words from the story.")
VOCAB = [
    {"word": "faint", "ipa": "/feɪnt/", "pos": "adjective", "ar": "خافت", "meaning": "weak and hard to see or hear", "example": "The stars grew faint."},
    {"word": "creep", "ipa": "/kriːp/", "pos": "verb", "ar": "يزحفُ ببطء", "meaning": "to move slowly and quietly", "example": "The cold came creeping across the fields."},
    {"word": "beg", "ipa": "/beɡ/", "pos": "verb", "ar": "يتوسّل", "meaning": "to ask for something desperately", "example": "His people had begged him to stay."},
    {"word": "flicker", "ipa": "/ˈflɪk.ər/", "pos": "verb", "ar": "يرتعشُ (اللهب)", "meaning": "(a flame) to burn unsteadily", "example": "His lantern was flickering."},
    {"word": "fearless", "ipa": "/ˈfɪə.ləs/", "pos": "adjective", "ar": "شجاعٌ لا يخاف", "meaning": "having no fear", "example": "Maren's voice, loud and fearless."},
]
WSAY = {
    "faint": "Faint. Weak and hard to see or hear. The stars grew faint.",
    "creep": "Creep. To move slowly and quietly. The cold came creeping across the fields.",
    "beg": "Beg. To ask for something desperately. His people had begged him to stay.",
    "flicker": "Flicker. When a flame burns unsteadily. His lantern was flickering.",
    "fearless": "Fearless. Having no fear. Maren's voice, loud and fearless.",
}
for v in VOCAB:
    add(C, "N", WSAY[v["word"]], section="words", slide="word-" + v["word"], tts="[clearly, slowly] " + WSAY[v["word"]])
add(C, "N", "Which line from the story stayed with you? Tell me in the comments.", section="outro", slide="outro",
    tts="[warmly] Which line from the story stayed with you? Tell me in the comments.")

lines = []
for i, l in enumerate(L, 1):
    d = {"id": i, "chunk": f"{l['block']}-{l['spk']}", "speaker": l["spk"], "section": l["section"], "text": l["text"], "tts": l["tts"]}
    if l["slide"]:
        d["slide"] = l["slide"]
    p = l["pause"] or PAUSES.get(l["text"], 0)
    if l["text"].startswith("Because sometimes the bravest heart"):
        p = 2.5
    if l["section"] == "words" and l["slide"] != "words-intro":
        p = 1.4
    if p:
        d["pause"] = p
    if l["section"] == "title":
        d["min_dur"] = 5.5
    elif l["section"] == "chapter":
        d["min_dur"] = 4.2
    if l["shots"]:
        d["shots"] = l["shots"]
    if l["parts"]:
        d["parts"] = [{"en": e, "ar": a} for e, a in l["parts"]]
        assert " ".join(p["en"] for p in d["parts"]).replace("  ", " ") == l["text"], l["text"]
    elif l["ar"]:
        d["ar"] = l["ar"]
    if l["section"] in ("story", "hook"):
        assert "ar" in d or "parts" in d, l["text"]
    lines.append(d)

story = {
    "slug": "keeper-of-the-last-flame",
    "title": "The Keeper of the Last Flame",
    "title_ar": "حارس الشعلة الأخيرة",
    "level": "B1–C1",
    "style": STYLE, "negative": NEG,
    "characters": [{"id": k, "bible": v} for k, v in BIBLE.items()],
    "locations": [{"id": k, "bible": v} for k, v in LOC.items()],
    "references": references,
    "chapters": [{"n": 1, "title": "A Small Light", "ar": "نورٌ صغير"},
                 {"n": 2, "title": "The Marsh of Whispers", "ar": "مستنقع الهمسات"},
                 {"n": 3, "title": "The Prince of Ashes", "ar": "أمير الرماد"},
                 {"n": 4, "title": "The Ice Gate", "ar": "بوّابة الجليد"},
                 {"n": 5, "title": "The First Flame", "ar": "الشعلة الأولى"},
                 {"n": 6, "title": "Home", "ar": "العودة إلى البيت", "label": "Epilogue"}],
    "slide_bgs": {"title": "S08", "chapter-1": "R4", "chapter-2": "S11", "chapter-3": "S16", "chapter-4": "S22",
                  "chapter-5": "S08", "chapter-6": "S35", "words-intro": "S37", "word": "S37", "outro": "S37"},
    "thumb_shot": "S32", "thumb_text": "THE LAST FLAME",
    "shots": shots,
    "lines": lines,
    "vocab": VOCAB,
    "outro": {"text": "Which line from the story stayed with you? Tell me in the comments."},
}
json.dump(story, open("story.json", "w"), ensure_ascii=False, indent=1)

# voice chunk texts
import collections, os
os.makedirs("voice_text", exist_ok=True)
ch = collections.OrderedDict()
for l in lines:
    ch.setdefault(l["chunk"], []).append(l["tts"])
tot = 0
for c, ts in ch.items():
    txt = "\n\n".join(ts)
    open(f"voice_text/{c}.txt", "w").write(txt)
    tot += len(txt)
    print(f"{c:14s} {len(ts):2d} lines {len(txt):5d} chars")
print("total chars", tot, "chunks", len(ch), "lines", len(lines), "shots", len(shots))
