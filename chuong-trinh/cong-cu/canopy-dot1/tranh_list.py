import json,re,collections
D=json.load(open('days2.json'))
EXCL=set("""Mr|Miss|end|nice|name|how old|understand|count|how many|today|hooray|Monday|week|Tuesday|Wednesday|Thursday|start|question|find|day|class|Sunday|Friday|Saturday|kid|lesson|enjoy|June|October|January|March|December|month|now|which|look at|well done|mine|yours|complete|right|see|o'clock|at|yesterday|1st|2nd|3rd|8th|whose|from|really|tomorrow|number|again|when|say|4th|5th|31st|add|date|new|noon|take|way|every day|Saturday morning|tomorrow morning|spell|answer|Chinese|like|favourite|great|with|think|place|all|English|thing|alphabet|then|first|also|part|people|employee|don't worry|oh dear|older|by|easy|how|very|so|have got|has got|a lot of|a little|middle|too|through|into|nature|stars|top|front|next|behind|on|under|in|me|there|near|far|fine|between|over there|where|look|want|please|here|ask|would|him|will|much|would like|closed|open|share|Merry Christmas|Happy Halloween|Happy New Year|evening|afternoon|night|morning|teeth|women|television|bicycle|soccer|store|lorry|grey|dancing|singing|drawing|picture|colour|talent|study|work|help|give|drink|eat|fantastic|beautiful|thank you|goodbye|hello|in the day|at night|in the tree|behind the door|next to|in front of|Beijing|Shanghai|China|trip|story|song|photo|hobby|sport|job|animal|food|thing|clothes|toy|room|home|place|fruit|family""".split('|'))
HINT={
"eight o'clock":"a round wall clock whose hands show eight o'clock, dots instead of numerals",
"seven o'clock":"a round clock whose hands show seven o'clock, dots instead of numerals",
"twelve o'clock":"a round clock whose hands both point straight up (twelve o'clock), dots instead of numerals",
"one o'clock":"a round clock whose hands show one o'clock, dots instead of numerals",
"two o'clock":"a round clock whose hands show two o'clock, dots instead of numerals",
"nine o'clock":"a round clock whose hands show nine o'clock, dots instead of numerals",
"clock":"a round wall clock, dots instead of numerals",
"calendar":"Bông points at a big wall calendar made of plain coloured squares, no writing",
"weekend":"Bông and her family relaxing happily in a park on a weekend, sunny",
"birthday":"Anna in a party hat in front of a birthday cake with candles",
"present":"a wrapped gift box with a ribbon","card":"a folded greeting card with a heart drawing, no writing",
"woman":"a smiling young woman","boy":"a smiling boy (Leo)","Mid-Autumn Festival":"Vietnamese-Chinese Mid-Autumn night: children holding lanterns under a full moon, mooncakes on a table",
"lion dance":"a colourful lion dance performance","red envelope":"a red envelope with gold pattern, no characters",
"Lunar New Year":"Lunar New Year family scene with red decorations and peach blossoms, no characters",
"Father Christmas":"Father Christmas with a sack of presents","trick or treat":"children in Halloween costumes holding candy bags at a door",
"get up":"Bông getting out of bed in the morning, stretching","wake up":"Leo waking up in bed with an alarm clock ringing",
"go to sleep":"Vũ sleeping in bed at night","brush":"Anna brushing her teeth with a toothbrush","wash":"Bông washing her hands at a sink",
"talk":"Leo and Xiaomei talking to each other","read":"Anna reading a book","sing":"Bông singing happily","draw":"Vũ drawing with crayons",
"dance":"Xiaomei dancing","watch":"Leo watching TV","listen":"Anna listening with her hand cupped to her ear","cook":"Bông's dad cooking in a kitchen",
"ride":"Vũ riding a bike","catch":"Leo catching a ball","kick":"Vũ kicking a football","hit":"Leo hitting a ball with a hockey stick",
"write":"Xiaomei writing in a notebook","play":"children playing in a playground","buy":"Anna buying an apple at a shop counter",
"walk":"Bông walking along a path","sit":"Leo sitting on a chair","drive":"a man driving a car","swim":"Vũ swimming in a pool",
"pick":"Bông picking an apple from a tree","put":"Leo putting a teddy bear into a box","stand":"Anna standing straight",
"stop":"a red stop sign shape with no letters, and a child stopping","hide":"Vũ hiding behind a door, peeking out","throw":"Xiaomei throwing a ball",
"clean":"Bông cleaning a table with a cloth","skateboarding":"Leo skateboarding","fishing":"Leo's dad fishing by a river",
"love":"Bông hugging her mom with little hearts","silly":"Vũ making a silly funny face","funny":"a funny clown",
"busy":"a busy mom carrying many bags and a phone","dark":"a dark room at night with a small lamp","dirty":"a dirty muddy dog",
"scary":"a scary but cute cartoon monster in the dark","round":"a big round ball","cute":"a cute little kitten","pretty":"a pretty flower dress",
"ugly":"an ugly duckling (grey, scruffy)","fat":"a fat pig","thin":"a thin tall dog","young":"a young woman","old":"an old grandpa with a walking stick",
"tall":"a tall giraffe","short":"a short boy next to a tall man","big":"a big elephant","small":"a small mouse","long":"a long snake",
"hungry":"Leo holding his tummy, hungry","tired":"Anna yawning, tired","happy":"Bông smiling happily","sad":"Vũ looking sad","angry":"Leo looking angry",
"cold":"Xiaomei shivering in a scarf, cold","rainy":"rain falling, a child with an umbrella","sunny":"a bright sunny sky","cloudy":"a cloudy grey sky",
"dad":"a smiling dad","mom":"a smiling mom","father":"a smiling father","mother":"a smiling mother","aunt":"a smiling young aunt","uncle":"a smiling uncle",
"older sister":"an older sister holding her little sister's hand","sister":"two sisters","brother":"two brothers","grandma":"a smiling grandma","grandpa":"a smiling grandpa",
"baby":"a baby","teacher":"Mr Nam the teacher in the classroom (light-blue shirt, green book)","friend":"Leo and Vũ as friends, arm in arm",
"classmate":"children sitting together in a classroom","student":"a student at a desk","doctor":"a doctor with a stethoscope","chef":"a chef with a white hat",
"dentist":"a dentist with a mirror tool","driver":"a bus driver at the wheel","nurse":"a nurse","farmer":"a farmer with a hat in a field",
"firefighter":"a firefighter with a hose","waiter":"a waiter carrying a tray","costume":"a black cat costume","monster":"a friendly cartoon monster",
"alien":"a friendly green cartoon alien","teddy":"a teddy bear","have got":"","kiwi":"a kiwi fruit cut in half","lime":"a green lime","bean":"green beans",
"pea":"green peas in a pod","steamed bun":"Chinese steamed buns (baozi)","dumpling":"a Chinese dumpling","dumplings":"a plate of Chinese dumplings",
"meatballs":"a bowl of meatballs","menu":"a restaurant menu with food pictures, no words","comic":"a comic book with picture panels, no words",
"poster":"a poster with a rocket picture on a wall, no words","board game":"a board game with dice and coloured counters",
"radio":"an old radio","tablet":"a tablet computer","phone":"a mobile phone","computer":"a computer","camera":"a camera",
"TV":"a television","music":"musical notes coming from a speaker","paper":"a sheet of paper","handbag":"a handbag","rug":"a rug on the floor",
"hall":"the hall of a house with a coat stand","floor":"a wooden floor","wall":"a wall of a room","mat":"a small mat","bookcase":"a bookcase with books",
"cupboard":"a cupboard","armchair":"an armchair","bathroom":"a bathroom","mirror":"a mirror","library":"a library","cinema":"a cinema with a screen and seats",
"bookshop":"a bookshop","hospital":"a hospital building with a red cross","restaurant":"a restaurant","shop":"a small shop","park":"a park","zoo":"a zoo",
"farm":"a farm","barn":"a red barn","street":"a street with houses","playground":"a playground","garden":"a garden","forest":"a forest","beach":"a beach",
"pool":"a swimming pool","sea":"the sea","river":"a river","mountain":"a mountain","sky":"the blue sky","sun":"the sun","moon":"the moon at night",
"star":"a star in the night sky","cloud":"a white cloud","snow":"snow falling","snowman":"a snowman","tree":"a tree","flower":"a flower","grass":"grass",
"stone":"a stone","sand":"sand with a bucket","shell":"a sea shell","jellyfish":"a jellyfish","swan":"a white swan","duckling":"a little duckling",
"pumpkin":"a Halloween pumpkin","lantern":"a red paper lantern","mooncake":"a mooncake","fireworks":"fireworks in the night sky","peach flowers":"pink peach blossoms",
"Christmas tree":"a Christmas tree","Christmas":"a Christmas scene with a tree and presents","Halloween":"a Halloween scene with pumpkins",
"lemonade":"a glass of lemonade","sweets":"colourful sweets","chocolate":"a chocolate bar","pie":"a pie","coconut":"a coconut","candle":"a candle",
"balloon":"a balloon","kite":"a kite","robot":"a toy robot","guitar":"a guitar","piano":"a piano","football":"a football","hockey":"a hockey stick and puck",
"skateboard":"a skateboard","baseball cap":"a baseball cap","bat":"a baseball bat","badminton":"badminton racket and shuttlecock","basketball":"a basketball",
"baseball":"a baseball","doll":"a doll","ball":"a ball","bike":"a bike","car":"a car","bus":"a yellow bus","train":"a train","plane":"a plane","motorbike":"a motorbike",
"taxi":"a yellow taxi","ship":"a big ship","boat":"a small boat","helicopter":"a helicopter","truck":"a truck","box":"a box","chair":"a chair","sofa":"a sofa",
"house":"a house","bed":"a bed","table":"a table","door":"a door","window":"a window","lamp":"a lamp","bowl":"a bowl","cup":"a cup","chopsticks":"a pair of chopsticks",
"neck":"a giraffe's long neck","swing":"a monkey on a swing","tail":"a monkey's long tail","money":"coins and notes, no numbers","pet":"a child with a pet dog",
"lizard":"a lizard","finger":"a hand with one finger pointing","tooth":"a tooth","face":"a child's smiling face","hand":"a hand","foot":"a foot","arm":"an arm","leg":"a leg",
"ear":"an ear","head":"a head","nose":"a nose","hair":"long hair","homework":"Leo doing homework at a desk","breakfast":"a breakfast table with bread, egg and milk",
"lunch":"a lunch plate with rice and vegetables","dinner":"a family eating dinner","bath":"Vũ having a bath with bubbles","sleep":"a child sleeping",
"school":"a school building","painting":"a painting on an easel","paint":"Bông painting a picture","photo":"","orange":"an orange",
"black":"a black cat","white":"a white rabbit","red":"a red apple","blue":"a blue ball","brown":"a brown bear","yellow":"a yellow banana",
"juice":"a glass of orange juice","milk":"a glass of milk","water":"a glass of water","soup":"a bowl of soup","meat":"a piece of meat","vegetable":"vegetables",
"rice":"a bowl of rice","sausage":"a sausage","onion":"an onion","carrot":"a carrot","potato":"a potato","tomato":"a tomato","lemon":"a lemon","pear":"a pear",
"grape":"grapes","mango":"a mango","pineapple":"a pineapple","watermelon":"a watermelon slice","cake":"a cake","egg":"an egg","bread":"bread","noodles":"a bowl of noodles",
}
words=collections.OrderedDict()
for d in D:
    for lab,t in d['en']['tu']:
        if t in EXCL or t.lower() in {x.lower() for x in words}: continue
        h=HINT.get(t)
        if h=='' : continue
        words[t]=h or f"a clear picture of '{t}'"
ph=collections.OrderedDict()
wl={w.lower() for w in words}|{x.lower() for x in EXCL}
for d in D:
    for t in d['en']['cum']:
        k=t.lower().strip(' !?.')
        if k in wl or k in ph: continue
        ph[k]=t
print(len(words), len(ph))
json.dump({'tu':words,'cum':ph},open('tranh_list.json','w'),ensure_ascii=False,indent=0)
print([w for w,h in words.items() if h.startswith('a clear picture')])
