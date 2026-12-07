import json, re
T = {
'H1': """[warmly] جملتك صح… بس تبان جملة متعلّم. في سبع دقايق بتطلع بخمسطعش تعبير، من السهل للصعب. وعند كل سؤال، خمّن قبل لا أقول الجواب.|بدل very important، قول crucial. يعني مهم لدرجة إن كل شي يعتمد عليه.|وبدل problem كل مرة، عندك issue للمشكلة العادية… و setback لما شي يأخّرك عن هدفك.|مليون ساعة؟ هذا اسمه exaggerate، يعني تبالغ.|سؤال: تلفونك من سنة ألفين وعشرة… وش تسميه بالإنجليزي؟ عندك ثلاث ثواني.|obsolete، يعني انتهى زمنه وما عاد أحد يستخدمه.|وآخر وحدة في هالجزء: talk into، يعني أحد يقنعك تسوي شي ما كنت ناوي عليه.""",
'H2': """count me in، يعني أنا معكم. ولو ما تبي، تقول count me out.|لما أحد يعطيك سبب مقنع، رد عليه: fair enough. يعني ماشي، معك حق.|ولما تحتاج وقت تفكر قبل ما تقرر، قول: let me sleep on it.|ربعك قال لك هالجملة… وش يقصد؟|يمزح معك! pull someone's leg، يعني تمزح مع أحد وتخليه يصدق.|وهذي للمتقدمين: bite the bullet. يعني تسوي الشي الصعب اللي كنت تأجله.""",
'H3': """في الإنجليزي، فيه كلمات تمشي مع بعض. ولو بدّلتها، الجملة تطلع غريبة.|لا لا… ما نقول do a decision. نقول make a decision.|والمطر القوي؟ مو strong rain… نقول heavy rain.|كمّل الجملة: please… blank… attention.|pay attention. كأنك تدفع انتباهك.|ولما تتحمل المسؤولية، تقول: take responsibility.|وآخر وحدة، حتى المتقدمين يغلطون فيها: pose a threat. يعني يشكّل خطر.|خلنا نشوف كم تذكرت… عدّ معي.|لو تذكرت عشرة أو أكثر، إنجليزيك قوي.|اكتب جملة بأي تعبير عجبك في التعليقات. وعلّق «كتاب» وتوصلك هدية. والكلمات كلها من كتب Mastering English Library.""",
'H4': """مثلاً في الشغل، لما تقول إن الاجتماع crucial، الكل بيفهم إنه ما ينفع تغيب عنه.|و issue تنفع في الإيميلات الرسمية، بدل ما تكتب problem في كل سطر.|وإذا أحد قال لك إنه مشى مية كيلو… قول له: you're exaggerating.|و obsolete تنقال على الأجهزة والأنظمة القديمة… مو على الناس، انتبه!|ولاحظ: talk someone into… الشخص يجي في النص.|قبل ما نكمل، خلنا نراجع. شوف المعنى بالعربي، وقل الكلمة بصوت عالي قبل لا تطلع.""",
'H5': """count me out مفيدة لما ربعك يعزمونك وأنت ما تبي… وتبان مؤدب.|و fair enough تقولها وأنت مقتنع… مو زعلان.|و sleep on it ما تعني إنك بتنام حرفياً… يعني بتعطي نفسك وقت تفكر.|ولو أنت اللي تمزح، تقول: I'm just kidding… أو I'm pulling your leg.|ويقولون إن أصلها من زمان، الجرحى كانوا يعضّون على رصاصة وقت العلاج من الألم.|مراجعة سريعة: شوف المعنى، وقل التعبير قبل لا يطلع.""",
'H6': """ونفس الشي: make a mistake… مو do a mistake.|و heavy تمشي مع traffic بعد: heavy traffic، يعني زحمة قوية.|وتقدر تقول: pay a visit… يعني تزور أحد.|وفي الشغل تسمع كثير: who's responsible for this?|وهذي تسمعها كثير في الأخبار والتقارير… كلمة رسمية.|آخر مراجعة قبل النهاية: شوف المعنى، وقل التعبير بصوت عالي.""",
'S': "Sleep is crucial for your memory.|We had a small setback, but we're back on track.|Don't exaggerate. It was ten minutes.|My old phone is completely obsolete.|My friend talked me into buying it.|Football tonight?|I can't come, I have an exam. Fair enough.|It's a big decision. Let me sleep on it.|Relax, I'm just pulling your leg.|I finally bit the bullet and booked the exam.|I made a decision.|There was heavy rain last night.|Please pay attention.|I take full responsibility.|Smoking poses a serious threat to health.",
'S2': "It's crucial to arrive on time.|There's an issue with my visa.|He always exaggerates his stories.|Fax machines are obsolete now.|She talked me into joining the gym.|Pizza tonight? Count me out, I'm on a diet.|You're tired? Fair enough, let's go home.|I won't decide now. I'll sleep on it.|Don't worry, he's pulling your leg.|Just bite the bullet and call him.|We need to make a decision today.|Heavy rain is expected tomorrow.|You're not paying attention!|Good leaders take responsibility for their mistakes.|Climate change poses a threat to many cities.",
'A': "This is very important, and I have a big problem.|I waited a million hours!|Count me in!|I did a decision."}
T = {k: [re.sub(r'\[[^\]]*\]\s*', '', x).strip() for x in v.split('|')] for k, v in T.items()}
d = json.load(open('timeline.json')); cues = []
for s in d['scenes']:
    L = s.get('lines', []); M = s.get('more', [])
    if s['type'] == 'quiz': times = [s['q_v'], s['ex_v'], s['exp_v']]
    elif s['type'] == 'recap': times = s['v'] + s['v2']; L = L + s['after']
    else: times = s.get('v', [])
    pairs = list(zip(L, times)) + list(zip(M, s.get('m', [])))
    for (k, i), (a, b) in pairs: cues.append((a, b, T[k][i]))
cues.sort()
def ts(x): h = int(x // 3600); m = int(x % 3600 // 60); s = x % 60; return f'{h:02}:{m:02}:{int(s):02},{int(s % 1 * 1000):03}'
open('long-1.srt', 'w').write('\n'.join(f'{n+1}\n{ts(a)} --> {ts(b)}\n{t}\n' for n, (a, b, t) in enumerate(cues)))
print(len(cues))
