"""Lệnh vẽ tranh đợt 1 Canopy: tranh từ + tranh cụm, lưới 3×3, 2K, nét A, gửi kèm tờ mẫu nhân vật."""
import json, re
T = json.load(open('tranh_list.json'))
ABS = set("""yesterday was|tomorrow is|say the date|thirty-one days|twelve months|five minutes|first … then …|is an employee|don't like|doesn't grow|time to stop|it takes twenty minutes|gray|we eat|this week|at the weekend|Tuesday, December 3rd|June 8th|December 4th|tomorrow is Wednesday|in the morning|in the evening|at noon|my hobby|in China|cooking|like singing|like eating|want to drink|can swim|can fly|six years old|after dinner|before it's dark|a busy part of town|very big|very long|very tall|very short|so tall|in the middle|on the first floor|you are my friend|my birthday is June 8th|get up at seven o'clock|I'd like noodles, please|I'd like juice|I'd like noodles|I will help him|help me, please|give me the menu|the menu, please|from my house to school|zoo animals|lots of animals|a lot of animals|oink oink|moo moo|baa baa|quack quack|wake up, Leo|say goodnight|find the hospital|live in this town|love my job|study English|my family|with my family|with my friend|go home|go to work|see animals|on the way to school|no phone, no tablet|reading, singing, dancing|kick and catch|an easy trip|the wheels go round and round|Talent Day|cute animals|in front of me|behind me|next to me|next to you|in the box|on top of the box|on the table|under the bed|under the chair|under my chair|on the floor|on the mat|in the sky|in the sea|on the beach|on the farm|in the barn|in my room|bright stars|a little cloud""".split('|'))
ART = re.compile(r'^(a|an|the|some|my)\s+')
words = T['tu']; wl = {w.lower(): w for w in words}
items = [('tu', w, h) for w, h in words.items()]
reuse = {}
for k, p in T['cum'].items():
    if p in ABS: continue
    base = ART.sub('', k)
    if base in wl: reuse[p] = wl[base]; continue
    items.append(('cum', p, f"a clear scene showing '{p}'"))
STYLE = ("Draw in the approved 'Canopy' style shown in the attached reference sheet (style A, slightly grown-up): the children look about 8 years old, "
         "head about one fifth of body height, faces slightly less round, clean medium-thin dark-brown outline, soft flat colours with gentle cel shading. "
         "When a picture needs one of the cast (Bông, Leo, Anna, Xiaomei, Vũ, Puppy, Mr Nam the teacher), copy hair and outfit exactly from the reference; "
         "when it needs another person (parents, workers, strangers), draw a generic person who does NOT look like any cast member. ")
RULES = ("A 3x3 grid of 9 separate small illustrations on one square sheet, separated by plain pure-white gutters; each picture has a very pale warm background and is centred in its cell. "
         "Correct anatomy: exactly two arms and two legs per person, five fingers on each human hand. "
         "No text, no letters, no numbers, no Chinese characters, no labels, no watermark anywhere. Each picture must clearly show its subject to an 8-year-old. ")
sheets = []
for i in range(0, len(items), 9):
    grp = items[i:i + 9]
    panels = ' '.join(f"Panel {j + 1} ({x[1]}): {x[2]}." for j, x in enumerate(grp))
    teach = any('Mr Nam' in x[2] for x in grp)
    sheets.append({'id': f'C1T{i // 9 + 1:02d}', 'items': [[x[0], x[1]] for x in grp],
                   'refs': ['nhan-vat/dan_nhan_vat_net_A.webp'] + (['nhan-vat/thay_to_mau_canopy.webp'] if teach else []),
                   'prompt': RULES + STYLE + panels})
json.dump({'sheets': sheets, 'reuse': reuse}, open('img_jobs.json', 'w'), ensure_ascii=False, indent=0)
n_tu = sum(1 for x in items if x[0] == 'tu'); n_cum = len(items) - n_tu
print('tranh từ', n_tu, '| tranh cụm vẽ mới', n_cum, '| cụm dùng lại tranh từ', len(reuse), '| tờ 3×3', len(sheets),
      '| USD batch', round(len(sheets) * 0.0252, 2), '+30% vẽ lại', round(len(sheets) * 0.0252 * 1.3, 2))
print(sheets[0]['prompt'][:900])
