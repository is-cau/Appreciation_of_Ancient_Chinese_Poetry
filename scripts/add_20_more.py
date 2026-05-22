"""
Add 20 more poems (IDs 81–100) to reach 100 total.
"""
import json
import os
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.join(SCRIPT_DIR, '..', 'assets', 'data')

def load(path):
    with open(path, 'r', encoding='utf-8') as f:
        return json.load(f)

def save(path, data):
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

poems_path = os.path.join(BASE, 'poems.json')
lines_path = os.path.join(BASE, 'famous_lines.json')
authors_path = os.path.join(BASE, 'authors.json')

poems = load(poems_path)
lines = load(lines_path)
authors = load(authors_path)

existing_ids = {p['id'] for p in poems}
existing_line_ids = {l['id'] for l in lines}
existing_author_names = {a['name'] for a in authors}

next_id = max(existing_ids) + 1 if existing_ids else 1
next_line_id = max(existing_line_ids) + 1 if existing_line_ids else 1

# ---- New authors ----
new_authors = [
    {"name": "周敦颐", "dynasty": "宋", "description": "北宋哲学家，理学家，著有《爱莲说》《太极图说》，被尊为理学开山"},
    {"name": "王冕", "dynasty": "元", "description": "元末明初诗人、画家，号煮石山农，以画梅著称"},
    {"name": "郑燮", "dynasty": "清", "description": "清代书画家、文学家，号板桥，'扬州八怪'之一，以诗书画三绝著称"},
]

for a in new_authors:
    if a['name'] not in existing_author_names:
        authors.append(a)
        existing_author_names.add(a['name'])
        print(f"  + 作者: {a['name']}")

# ---- New poems ----
new_poems = [
    {
        "id": next_id,
        "title": "江城子·乙卯正月二十日夜记梦",
        "author": "苏轼",
        "dynasty": "宋",
        "type": "词",
        "content": "十年生死两茫茫，不思量，自难忘。\n千里孤坟，无处话凄凉。\n纵使相逢应不识，尘满面，鬓如霜。\n\n夜来幽梦忽还乡，小轩窗，正梳妆。\n相顾无言，惟有泪千行。\n料得年年肠断处，明月夜，短松冈。",
        "translation": "十年来生死相隔两茫茫，不去思量，却也自然难以忘怀。你的孤坟远在千里之外，没有地方可以诉说凄凉。纵然再相逢你恐怕也认不出我了，我已是满面尘土，两鬓如霜。\n\n夜里幽梦中我忽然回到了故乡，小轩窗下，你正在梳妆。相互看着却说不出话，只有泪水流了千行。料想你年年断肠的地方，就在那明月之夜，短松掩映的山冈。",
        "appreciation": "千古悼亡词之首。开篇'十年生死两茫茫'，将生死之隔写得如同迷雾笼罩。全词以梦境为线索，上阕写死别之痛与沧桑之变，'尘满面，鬓如霜'以极简笔墨勾勒十年风霜。下阕以梦境写相见，'相顾无言，惟有泪千行'——梦中的相会没有拥抱叙旧，只有无声的泪水，正因无言，才更见深情之至。末句回到现实，'明月夜，短松冈'的意象清冷孤绝，思念绵绵无尽。",
        "notes": [
            {"word": "茫茫", "pinyin": "máng máng", "meaning": "渺茫，模糊不清"},
            {"word": "不思量", "pinyin": "bù sī liáng", "meaning": "不刻意去想"},
            {"word": "轩窗", "pinyin": "xuān chuāng", "meaning": "窗户，小窗"},
            {"word": "短松冈", "pinyin": "duǎn sōng gāng", "meaning": "长满矮松树的山冈，指坟地"}
        ]
    },
    {
        "id": next_id + 1,
        "title": "声声慢·寻寻觅觅",
        "author": "李清照",
        "dynasty": "宋",
        "type": "词",
        "content": "寻寻觅觅，冷冷清清，凄凄惨惨戚戚。\n乍暖还寒时候，最难将息。\n三杯两盏淡酒，怎敌他、晚来风急？\n雁过也，正伤心，却是旧时相识。\n\n满地黄花堆积，憔悴损，如今有谁堪摘？\n守着窗儿，独自怎生得黑？\n梧桐更兼细雨，到黄昏、点点滴滴。\n这次第，怎一个愁字了得！",
        "translation": "寻来找去，周围冷冷清清，心中凄凄惨惨悲悲戚戚。乍暖还寒的时节，最难以调养身体。三杯两盏淡薄的酒，怎能抵挡傍晚急来的寒风？大雁飞过，正叫人伤心，却是从前相识的那一只。\n\n满地菊花堆积，枯槁凋零，如今还有谁去采摘？独守窗前，一个人怎么熬到天黑？梧桐叶上再添细雨声，到黄昏，点点滴滴敲在心上。这光景，怎一个'愁'字能够说尽！",
        "appreciation": "李清照南渡后的代表作，以叠字开篇——'寻寻觅觅，冷冷清清，凄凄惨惨戚戚'七组叠字一气呵成，空前绝后，将国破家亡后的孤独悲戚层层叠出。全词借景写情：淡酒不敌晚风、旧时相识的过雁、憔悴的满地菊花、到黄昏点点滴滴的梧桐细雨——每一个意象都浸透了'愁'。末句'怎一个愁字了得'是全词的呼喊：千般苦楚，岂是一个愁字可以概括的？",
        "notes": [
            {"word": "将息", "pinyin": "jiāng xī", "meaning": "调养，休养"},
            {"word": "怎敌他", "pinyin": "zěn dí tā", "meaning": "怎能抵挡那"},
            {"word": "怎生得黑", "pinyin": "zěn shēng de hēi", "meaning": "怎么熬到天黑"},
            {"word": "次第", "pinyin": "cì dì", "meaning": "光景，情形"}
        ]
    },
    {
        "id": next_id + 2,
        "title": "锦瑟",
        "author": "李商隐",
        "dynasty": "唐",
        "type": "诗",
        "content": "锦瑟无端五十弦，一弦一柱思华年。\n庄生晓梦迷蝴蝶，望帝春心托杜鹃。\n沧海月明珠有泪，蓝田日暖玉生烟。\n此情可待成追忆，只是当时已惘然。",
        "translation": "华美的锦瑟无缘无故有五十根弦，每一弦每一柱都让我追忆逝去的华年。庄子在清晨的梦中迷失于蝴蝶之变，望帝将春心托付给啼血的杜鹃。沧海上明月升起，鲛人的泪珠化作了珍珠；蓝田暖日下，美玉升起氤氲的轻烟。这些情感本可以留待将来追忆，只是当时就已经让人惘然若失。",
        "appreciation": "李商隐最神秘、最华美的诗篇。开篇以锦瑟起兴，五十弦暗合诗人年岁。中间四句连用四个典故——庄周梦蝶、望帝啼鹃、鲛人泣珠、蓝田日暖——形成四个平行又交叠的意象世界，每一幅画面都模糊了现实与梦幻的边界。全诗如雾中观花，无人能确切说出它在写什么，但所有人都能感受到那种刻骨的惘然与美的消逝。'此情可待成追忆，只是当时已惘然'已成为中国人表达追悔与怀念的经典句式。",
        "notes": [
            {"word": "锦瑟", "pinyin": "jǐn sè", "meaning": "装饰华美的瑟，一种弦乐器"},
            {"word": "无端", "pinyin": "wú duān", "meaning": "无缘无故，没来由"},
            {"word": "望帝", "pinyin": "wàng dì", "meaning": "古蜀国王杜宇，传说死后化为杜鹃鸟"},
            {"word": "蓝田", "pinyin": "lán tián", "meaning": "今陕西蓝田，以产玉著称"},
            {"word": "可待", "pinyin": "kě dài", "meaning": "岂待，哪等到"}
        ]
    },
    {
        "id": next_id + 3,
        "title": "破阵子·为陈同甫赋壮词以寄之",
        "author": "辛弃疾",
        "dynasty": "宋",
        "type": "词",
        "content": "醉里挑灯看剑，梦回吹角连营。\n八百里分麾下炙，五十弦翻塞外声，沙场秋点兵。\n\n马作的卢飞快，弓如霹雳弦惊。\n了却君王天下事，赢得生前身后名。可怜白发生！",
        "translation": "醉里挑亮灯火端详宝剑，梦中回到号角连天的军营。将烤牛肉分给麾下将士享用，五十弦瑟奏起边塞悲歌，秋日沙场上正在点兵。\n\n战马像的卢一样飞驰，弓弦如霹雳般震响。完成君王统一天下的大业，赢得生前身后的英名。可叹——白发已生！",
        "appreciation": "辛弃疾写这首词送给好友陈亮。全词以梦境写壮志：前九句用一组急速推进的镜头——挑灯看剑、沙场点兵、马作的卢、弓如霹雳——将抗金报国的豪情推到顶点。然而末句'可怜白发生'五个字，将前面所有的壮烈全部击碎——原来这一切只是梦，现实是白发苍苍、壮志未酬。五字结句如冷水浇头，是辛词中最沉痛的转折。",
        "notes": [
            {"word": "八百里", "pinyin": "bā bǎi lǐ", "meaning": "指牛，语出《世说新语》"},
            {"word": "麾下", "pinyin": "huī xià", "meaning": "部下，军中"},
            {"word": "的卢", "pinyin": "dì lú", "meaning": "一种烈性名马"},
            {"word": "霹雳", "pinyin": "pī lì", "meaning": "雷声，形容弓弦震响"}
        ]
    },
    {
        "id": next_id + 4,
        "title": "山居秋暝",
        "author": "王维",
        "dynasty": "唐",
        "type": "诗",
        "content": "空山新雨后，天气晚来秋。\n明月松间照，清泉石上流。\n竹喧归浣女，莲动下渔舟。\n随意春芳歇，王孙自可留。",
        "translation": "空寂的山中刚下过一场新雨，傍晚时分天气已带秋意。明月在松林间洒下清辉，清泉在石头上淙淙流淌。竹林喧响是洗衣女子的归来，莲叶晃动是渔船顺水而下。任随春日芳菲消歇，王孙自然可以在此久留。",
        "appreciation": "王维山水诗的代表作，'诗中有画'的典范。'明月松间照，清泉石上流'十字之中，有光、有影、有声、有色——明月是静，清泉是动，松间是上，石上是下，对仗工稳而毫无匠气。竹喧归浣女、莲动下渔舟，以'听'写'见'，人未至而声先闻，舟未现而莲先动，是极高明的侧面描写。全诗写秋日山居而不凋零，反而有春天的生机和安宁。",
        "notes": [
            {"word": "暝", "pinyin": "míng", "meaning": "日落，天黑"},
            {"word": "浣女", "pinyin": "huàn nǚ", "meaning": "洗衣服的女子"},
            {"word": "春芳歇", "pinyin": "chūn fāng xiē", "meaning": "春天的花草凋谢"},
            {"word": "王孙", "pinyin": "wáng sūn", "meaning": "贵族子弟，此处指隐士"}
        ]
    },
    {
        "id": next_id + 5,
        "title": "清明",
        "author": "杜牧",
        "dynasty": "唐",
        "type": "诗",
        "content": "清明时节雨纷纷，路上行人欲断魂。\n借问酒家何处有？牧童遥指杏花村。",
        "translation": "清明时节细雨纷纷飘落，路上行人心中愁苦如断魂。请问哪里有酒家可以歇脚？牧童遥遥指向那杏花深处的村庄。",
        "appreciation": "二十四字写尽清明。前两句以'雨纷纷'营造迷濛氛围，'欲断魂'三字将行人的愁苦推到极点——或许是想念亲人，或许是旅途困顿。后两句转为问答：'借问酒家何处有？牧童遥指杏花村。'牧童不答话，只用手指，这个'遥指'的动作比任何语言都更耐人寻味。杏花村的意境，酒香与花香交融，愁苦在遥遥一望中融化了。四句诗如四幅淡墨小品，是中国诗歌中最脍炙人口的绝句之一。",
        "notes": [
            {"word": "纷纷", "pinyin": "fēn fēn", "meaning": "密集飘落的样子"},
            {"word": "断魂", "pinyin": "duàn hún", "meaning": "形容哀伤到极点"},
            {"word": "借问", "pinyin": "jiè wèn", "meaning": "请问，打听一下"},
            {"word": "杏花村", "pinyin": "xìng huā cūn", "meaning": "杏花深处的村庄，后泛指酒家"}
        ]
    },
    {
        "id": next_id + 6,
        "title": "爱莲说",
        "author": "周敦颐",
        "dynasty": "宋",
        "type": "文",
        "content": "水陆草木之花，可爱者甚蕃。晋陶渊明独爱菊。自李唐来，世人甚爱牡丹。\n\n予独爱莲之出淤泥而不染，濯清涟而不妖，中通外直，不蔓不枝，香远益清，亭亭净植，可远观而不可亵玩焉。\n\n予谓菊，花之隐逸者也；牡丹，花之富贵者也；莲，花之君子者也。噫！菊之爱，陶后鲜有闻。莲之爱，同予者何人？牡丹之爱，宜乎众矣。",
        "translation": "水中陆上草木的花朵，可爱的很多。东晋陶渊明独爱菊花。自李唐以来，世人十分喜爱牡丹。\n\n我独爱莲花——从淤泥中长出却不被污染，在清波中洗濯却不显妖媚，茎干中通外直，不生枝蔓不长枝节，香气远播更加清芬，笔直洁净地挺立在水中，只可远远观赏而不可近前玩弄。\n\n我认为菊，是花中的隐士；牡丹，是花中的富贵者；莲，是花中的君子。唉！对菊花的喜爱，陶渊明之后很少听到了。对莲花的喜爱，和我一样的还有谁呢？对牡丹的喜爱，自然是很多人了。",
        "appreciation": "这篇短文以花喻人，建立了中国文化中'君子人格'的经典比喻。'出淤泥而不染，濯清涟而不妖'——莲花生于污泥却能保持洁净，正如君子身处俗世而不随波逐流。菊、牡丹、莲三种花对应三种人生：隐逸、富贵、君子。周敦颐选择了'可远观而不可亵玩'的莲花，追求的是一种不远离尘世但保持独立的高洁姿态。文字极简而意蕴深远，是古文中的珍珠。",
        "notes": [
            {"word": "蕃", "pinyin": "fán", "meaning": "众多"},
            {"word": "淤泥", "pinyin": "yū ní", "meaning": "河塘中沉积的污泥"},
            {"word": "濯", "pinyin": "zhuó", "meaning": "洗涤"},
            {"word": "亵玩", "pinyin": "xiè wán", "meaning": "亲近玩弄，不庄重地对待"},
            {"word": "噫", "pinyin": "yī", "meaning": "感叹词，表示叹息"}
        ]
    },
    {
        "id": next_id + 7,
        "title": "陋室铭",
        "author": "刘禹锡",
        "dynasty": "唐",
        "type": "文",
        "content": "山不在高，有仙则名。水不在深，有龙则灵。\n斯是陋室，惟吾德馨。\n苔痕上阶绿，草色入帘青。\n谈笑有鸿儒，往来无白丁。\n可以调素琴，阅金经。\n无丝竹之乱耳，无案牍之劳形。\n南阳诸葛庐，西蜀子云亭。\n孔子云：何陋之有？",
        "translation": "山不在于高，有仙人就出名。水不在于深，有龙就灵验。这虽是简陋的屋子，只因我的品德而充满馨香。苔藓爬上台阶一片碧绿，草色映入帘中满目青青。谈笑间有博学的鸿儒，往来的没有一个庸人。可以弹奏素琴，诵读佛经。没有嘈杂的音乐扰乱耳朵，没有公事文书劳累身心。（好比）南阳诸葛亮的茅庐，西蜀扬雄的读书亭。孔子说：有什么简陋的呢？",
        "appreciation": "刘禹锡被贬谪时所作，以自嘲写自信。开篇以山水起兴——'山不在高，有仙则名；水不在深，有龙则灵'——既是比兴，更是宣言：价值不取决于外在形式，而取决于内在品质。全篇以对偶句贯穿，'苔痕上阶绿，草色入帘青'写陋室之陋，'谈笑有鸿儒，往来无白丁'写陋室之雅。末尾以孔子'何陋之有'作结，从自嘲中升华出傲骨——我的心是富足的，陋室何陋之有？",
        "notes": [
            {"word": "陋室", "pinyin": "lòu shì", "meaning": "简陋的屋子"},
            {"word": "德馨", "pinyin": "dé xīn", "meaning": "品德高尚，声名远播"},
            {"word": "鸿儒", "pinyin": "hóng rú", "meaning": "博学的大儒"},
            {"word": "白丁", "pinyin": "bái dīng", "meaning": "没有功名的平民，指无学问之人"},
            {"word": "案牍", "pinyin": "àn dú", "meaning": "官府文书"}
        ]
    },
    {
        "id": next_id + 8,
        "title": "望庐山瀑布",
        "author": "李白",
        "dynasty": "唐",
        "type": "诗",
        "content": "日照香炉生紫烟，遥看瀑布挂前川。\n飞流直下三千尺，疑是银河落九天。",
        "translation": "阳光照耀香炉峰升起紫色烟霞，远远望去瀑布如白练挂在山前。飞泻而下的水流足有三千尺高，令人怀疑是银河从九重天上落了下来。",
        "appreciation": "李白笔下最壮观的瀑布。'生紫烟'三字将阳光、山峰、水雾调配成紫色的幻境，既是实景——香炉峰在日照下水汽蒸腾折射紫光，又是仙界氛围的营造。后两句以'三千尺'的夸张和'银河落九天'的比喻，将一条现实的瀑布变成了宇宙尺度奇观。全诗把一个可观赏的自然景观写成了超自然的奇迹，展现李白吞吐宇宙的想象力。",
        "notes": [
            {"word": "香炉", "pinyin": "xiāng lú", "meaning": "庐山香炉峰，形似香炉"},
            {"word": "生紫烟", "pinyin": "shēng zǐ yān", "meaning": "水汽在日光下呈现紫色烟雾"},
            {"word": "九天", "pinyin": "jiǔ tiān", "meaning": "九重天，天的最高处"}
        ]
    },
    {
        "id": next_id + 9,
        "title": "钱塘湖春行",
        "author": "白居易",
        "dynasty": "唐",
        "type": "诗",
        "content": "孤山寺北贾亭西，水面初平云脚低。\n几处早莺争暖树，谁家新燕啄春泥。\n乱花渐欲迷人眼，浅草才能没马蹄。\n最爱湖东行不足，绿杨阴里白沙堤。",
        "translation": "从孤山寺北走到贾亭西，春水初涨与湖岸齐平，云脚低垂贴向湖面。几处早来的黄莺争抢向阳的暖枝，谁家新归的燕子在啄衔春泥筑巢。纷繁的花朵渐渐迷乱了双眼，浅浅的青草刚能没过马蹄。最喜爱湖东那走也走不够的白沙堤，掩映在绿杨的浓荫里。",
        "appreciation": "白居易任杭州刺史时所作。全诗以'行'为线索——移步换景，从孤山寺一路走到白沙堤。中间四句是西湖春景的四幅特写：'早莺争暖树'的动态、'新燕啄春泥'的勤劳、'乱花迷人眼'的繁盛、'浅草没马蹄'的生机。'渐欲'和'才能'两个词暗示早春的时光正在流动——花在开，草在长，春天正在展开。末句'行不足'三字道出诗人对西湖春光的无限留恋。",
        "notes": [
            {"word": "孤山", "pinyin": "gū shān", "meaning": "西湖中的孤山，在里湖与外湖之间"},
            {"word": "云脚", "pinyin": "yún jiǎo", "meaning": "接近地面的云气"},
            {"word": "暖树", "pinyin": "nuǎn shù", "meaning": "向阳的树木"},
            {"word": "行不足", "pinyin": "xíng bù zú", "meaning": "游赏不够，走不够"}
        ]
    },
    {
        "id": next_id + 10,
        "title": "卜算子·咏梅",
        "author": "陆游",
        "dynasty": "宋",
        "type": "词",
        "content": "驿外断桥边，寂寞开无主。\n已是黄昏独自愁，更着风和雨。\n\n无意苦争春，一任群芳妒。\n零落成泥碾作尘，只有香如故。",
        "translation": "驿站外的断桥边上，寂寞地开着无人过问。已经是黄昏时分独自含愁，更兼风吹雨打。\n\n本无意苦苦争夺春光，任凭群芳嫉妒。凋零飘落化作泥土碾为灰尘，只有清香还和原来一样。",
        "appreciation": "这首词以梅花自喻，写尽陆游的孤高与坚贞。上阕写梅花的处境——'驿外断桥边'是荒凉之地，'寂寞开无主'是无人在意的孤独，再加上黄昏和风雨，层层加码表现环境的恶劣。下阕写梅花的态度——'无意苦争春'，不是争不过，而是不屑争。末句'零落成泥碾作尘，只有香如故'是千古名句：即便被碾成尘土，香气不改。梅花的香是品格，是一种至死不渝的坚守。",
        "notes": [
            {"word": "驿", "pinyin": "yì", "meaning": "古代官道上的驿站"},
            {"word": "开无主", "pinyin": "kāi wú zhǔ", "meaning": "开着却无人过问、无人欣赏"},
            {"word": "一任", "pinyin": "yī rèn", "meaning": "任凭，完全放任"},
            {"word": "碾作尘", "pinyin": "niǎn zuò chén", "meaning": "被车轮碾压化为尘土"}
        ]
    },
    {
        "id": next_id + 11,
        "title": "西江月·夜行黄沙道中",
        "author": "辛弃疾",
        "dynasty": "宋",
        "type": "词",
        "content": "明月别枝惊鹊，清风半夜鸣蝉。\n稻花香里说丰年，听取蛙声一片。\n\n七八个星天外，两三点雨山前。\n旧时茅店社林边，路转溪桥忽见。",
        "translation": "明月升上枝头惊起栖鹊，清风半夜传来蝉鸣声声。稻花飘香中仿佛在说着丰收的年景，耳边蛙声一片。\n\n天边远远缀着七八个星，山前飘落两三点雨。从前那个茅草小店就在社庙树林边上，路一转过溪桥便忽然出现。",
        "appreciation": "辛弃疾难得一见的闲适田园词。上阕以声音写夏夜——鹊惊声、蝉鸣声、蛙声，各种声响反而衬托出乡间夜行的宁静。'稻花香里说丰年'以香气写希望，'听取蛙声一片'以蛙声写丰收。下阕写天气变化——'七八个星'与'两三点雨'对仗轻巧，星星点点如画。末尾'路转溪桥忽见'，一个'忽'字传达出柳暗花明的惊喜，是一幅绝妙的夜景山水小品。",
        "notes": [
            {"word": "别枝", "pinyin": "bié zhī", "meaning": "斜出的树枝"},
            {"word": "黄沙", "pinyin": "huáng shā", "meaning": "黄沙岭，在江西上饶"},
            {"word": "社林", "pinyin": "shè lín", "meaning": "社庙旁的树林"},
            {"word": "茅店", "pinyin": "máo diàn", "meaning": "茅草盖顶的小客店"}
        ]
    },
    {
        "id": next_id + 12,
        "title": "芙蓉楼送辛渐",
        "author": "王昌龄",
        "dynasty": "唐",
        "type": "诗",
        "content": "寒雨连江夜入吴，平明送客楚山孤。\n洛阳亲友如相问，一片冰心在玉壶。",
        "translation": "寒雨笼罩江面连夜洒入吴地，清晨送别友人只见楚山孤峙。洛阳的亲友如果问起我的近况，就说我的心就像玉壶中的冰一样晶莹纯洁。",
        "appreciation": "这首送别诗最动人之处不是离情别绪，而是末句'一片冰心在玉壶'的自我剖白。当时王昌龄被贬谪江宁，身处逆境，他对洛阳亲友的嘱托不是诉苦，而是让辛渐带去一个清澈如冰、明净如玉的自己。'冰心在玉壶'的意象晶莹剔透，将诗人的品格具象化为一种可触可感的纯净之物。前两句的'寒雨''孤山'成为这片冰心的背景，越寒越孤，越显冰心之可贵。",
        "notes": [
            {"word": "平明", "pinyin": "píng míng", "meaning": "天刚亮，清晨"},
            {"word": "楚山", "pinyin": "chǔ shān", "meaning": "楚地的山，泛指江南的山"},
            {"word": "冰心", "pinyin": "bīng xīn", "meaning": "像冰一样纯净的心"},
            {"word": "玉壶", "pinyin": "yù hú", "meaning": "玉做的壶，象征高洁"}
        ]
    },
    {
        "id": next_id + 13,
        "title": "夜雨寄北",
        "author": "李商隐",
        "dynasty": "唐",
        "type": "诗",
        "content": "君问归期未有期，巴山夜雨涨秋池。\n何当共剪西窗烛，却话巴山夜雨时。",
        "translation": "你问我何时归来，我也不知道归期，这巴山的夜雨涨满了秋天池塘。什么时候才能和你一起在西窗下剪烛长谈，到时候再细细说起今夜巴山夜雨中我对你的思念。",
        "appreciation": "全诗四句，两次出现'巴山夜雨'，形成时间与空间的回环。第一处'巴山夜雨涨秋池'是当前的现实——孤独的诗人困在巴山夜雨中，秋池已满，思念更满。第二处'却话巴山夜雨时'是未来的回忆——设想将来重逢时，今日的孤独将成为温暖的话题。时空在这四行诗中折叠：现在的我、现在的你（在远方）、未来的我们、未来的回忆。这首诗用最朴素的字眼织出了最精巧的相思结构。",
        "notes": [
            {"word": "寄北", "pinyin": "jì běi", "meaning": "寄给北方的（妻子或友人）"},
            {"word": "巴山", "pinyin": "bā shān", "meaning": "泛指四川东部一带的山"},
            {"word": "何当", "pinyin": "hé dāng", "meaning": "什么时候才能"},
            {"word": "剪烛", "pinyin": "jiǎn zhú", "meaning": "剪去烛芯，使烛火更亮，借指夜谈"}
        ]
    },
    {
        "id": next_id + 14,
        "title": "凉州词·黄河远上白云间",
        "author": "王之涣",
        "dynasty": "唐",
        "type": "诗",
        "content": "黄河远上白云间，一片孤城万仞山。\n羌笛何须怨杨柳，春风不度玉门关。",
        "translation": "黄河远远地延伸上白云之间，一座孤城矗立在万仞高山之中。羌笛何必哀怨地吹奏《折杨柳》的曲调，春风本来就吹不到玉门关外。",
        "appreciation": "盛唐边塞诗的绝唱。开篇视野之辽阔令人震撼——黄河不是横着流，而是竖着'上'白云间，天地颠倒的视觉冲击将边塞的雄浑推到极致。'一片孤城万仞山'，孤城与万仞山并置，一小一大，一孤一壮。后两句写哀怨——'羌笛何须怨杨柳'，征人听到《折杨柳》的笛声思乡心切，但诗人劝慰：不必怨，春风本来就到不了这里。这无奈之中又透着豪迈——选择了边塞，便承受这份荒凉。",
        "notes": [
            {"word": "万仞", "pinyin": "wàn rèn", "meaning": "形容极高，一仞约八尺"},
            {"word": "羌笛", "pinyin": "qiāng dí", "meaning": "西北羌族的管乐器"},
            {"word": "杨柳", "pinyin": "yáng liǔ", "meaning": "指《折杨柳》笛曲，思乡之曲"},
            {"word": "玉门关", "pinyin": "yù mén guān", "meaning": "汉代边关，在今甘肃敦煌西北"}
        ]
    },
    {
        "id": next_id + 15,
        "title": "江南春",
        "author": "杜牧",
        "dynasty": "唐",
        "type": "诗",
        "content": "千里莺啼绿映红，水村山郭酒旗风。\n南朝四百八十寺，多少楼台烟雨中。",
        "translation": "千里江南莺歌燕舞，绿树映着红花，水边村庄与山城酒旗在风中招展。南朝遗留下来的四百八十座寺庙，有多少楼台都隐没在迷濛的烟雨之中。",
        "appreciation": "杜牧用二十八字为江南画了一幅全景图。'千里莺啼绿映红'七字包含了听觉（莺啼）、视觉（绿红相映）和空间（千里），一句拉出江南春天的辽阔画卷。'水村山郭酒旗风'加入人文景观——水边的村庄、山上的城郭、风中飘动的酒旗。后两句笔锋一转，引入历史维度：'南朝四百八十寺，多少楼台烟雨中'——昔日繁华的佛教寺庙，如今都在烟雨里若隐若现。春景与历史叠合，明媚中顿生沧桑之慨。",
        "notes": [
            {"word": "山郭", "pinyin": "shān guō", "meaning": "山边的城郭"},
            {"word": "酒旗", "pinyin": "jiǔ qí", "meaning": "酒店的旗帜，用以招揽客人"},
            {"word": "南朝", "pinyin": "nán cháo", "meaning": "宋齐梁陈四朝，都崇信佛教"},
            {"word": "楼台", "pinyin": "lóu tái", "meaning": "指寺庙的楼阁亭台"}
        ]
    },
    {
        "id": next_id + 16,
        "title": "小池",
        "author": "杨万里",
        "dynasty": "宋",
        "type": "诗",
        "content": "泉眼无声惜细流，树阴照水爱晴柔。\n小荷才露尖尖角，早有蜻蜓立上头。",
        "translation": "泉眼无声地流淌，仿佛珍惜那涓涓细流；树荫映在水中，喜爱这晴柔的夏日。小荷刚刚露出尖尖的角，早已有蜻蜓立在上面。",
        "appreciation": "一首小诗写尽了初夏的生机与静美。前两句写'静'——泉眼无声、树荫照水，'惜'和'爱'两字将无情之物赋予了人的情感，泉水舍不得多流、树影贪恋晴光。后两句写'动'——'小荷才露尖尖角，早有蜻蜓立上头'，一个'才'、一个'早'，将生命的萌发与大自然的呼应写得轻巧又精准。全诗如一幅写意小品，细处见大美，是中国诗歌中最清新可爱的绝句之一。",
        "notes": [
            {"word": "泉眼", "pinyin": "quán yǎn", "meaning": "泉水的出水口"},
            {"word": "惜", "pinyin": "xī", "meaning": "爱惜，舍不得"},
            {"word": "晴柔", "pinyin": "qíng róu", "meaning": "晴朗柔和的天气"},
            {"word": "尖尖角", "pinyin": "jiān jiān jiǎo", "meaning": "荷花初生时卷成尖角状的嫩叶"}
        ]
    },
    {
        "id": next_id + 17,
        "title": "墨梅",
        "author": "王冕",
        "dynasty": "元",
        "type": "诗",
        "content": "吾家洗砚池头树，朵朵花开淡墨痕。\n不要人夸好颜色，只留清气满乾坤。",
        "translation": "我家洗砚池边的梅树，朵朵花开都带着淡淡的墨痕。不需要别人夸它颜色鲜艳，只要清香之气充满天地之间。",
        "appreciation": "这首题画诗以墨梅自喻。'洗砚池头树'言梅树生长于笔墨之侧，花开带墨痕而非真色——这是画中之梅，也是诗人之梅。后两句是全诗的灵魂：'不要人夸好颜色，只留清气满乾坤'——不求外在的赞美，只求将内在的清白与香气留给世界。墨梅无鲜艳之色，只有黑白二色，正如君子不求外在浮华，只求内在品格。'清气满乾坤'五字气象宏远，心胸之阔令人肃然。",
        "notes": [
            {"word": "洗砚池", "pinyin": "xǐ yàn chí", "meaning": "洗砚台的池塘，暗用王羲之洗砚染黑池水的典故"},
            {"word": "淡墨痕", "pinyin": "dàn mò hén", "meaning": "指墨画梅花的淡淡痕迹"},
            {"word": "清气", "pinyin": "qīng qì", "meaning": "清新的香气，也指高洁的品格"},
            {"word": "乾坤", "pinyin": "qián kūn", "meaning": "天地，天下"}
        ]
    },
    {
        "id": next_id + 18,
        "title": "竹石",
        "author": "郑燮",
        "dynasty": "清",
        "type": "诗",
        "content": "咬定青山不放松，立根原在破岩中。\n千磨万击还坚劲，任尔东西南北风。",
        "translation": "紧紧咬住青山绝不松口，根原本就扎在破裂的岩石之中。历经千磨万击依然坚韧强劲，任凭你东西南北的狂风呼啸。",
        "appreciation": "郑板桥题写在竹石图上的诗。前两句写竹子的立足之地——不是在沃土中，而是在'破岩'里，一个'咬'字将竹子拟为斗士，写出了不向逆境低头的刚性。后两句写竹子的姿态——'千磨万击还坚劲'，风磨雨击不但不能摧毁它，反而让它更加坚韧。'任尔东西南北风'以一个'任'字收束，展现了'我自岿然不动'的从容。这是咏竹，更是郑板桥一生的自我写照——清贫、正直、不屈。",
        "notes": [
            {"word": "咬定", "pinyin": "yǎo dìng", "meaning": "紧紧咬住，比喻牢牢扎住根"},
            {"word": "破岩", "pinyin": "pò yán", "meaning": "破裂的岩石"},
            {"word": "磨", "pinyin": "mó", "meaning": "折磨，磨炼"},
            {"word": "坚劲", "pinyin": "jiān jìng", "meaning": "坚韧强劲"}
        ]
    },
    {
        "id": next_id + 19,
        "title": "元日",
        "author": "王安石",
        "dynasty": "宋",
        "type": "诗",
        "content": "爆竹声中一岁除，春风送暖入屠苏。\n千门万户曈曈日，总把新桃换旧符。",
        "translation": "在爆竹声中旧的一年过去了，春风送来暖意，人们饮下屠苏酒。初升的太阳照亮了千家万户，家家都把新桃符换下旧桃符。",
        "appreciation": "这首写春节的诗充满了除旧布新的希望。'爆竹声中一岁除'以听觉开场，噼噼啪啪的爆竹声中，旧年过去、新年到来。'春风送暖入屠苏'加入触觉——春风的暖，和味觉——屠苏酒的醇。后两句'千门万户曈曈日，总把新桃换旧符'，以日出的光明和换桃符的仪式，将新年气象推向高潮。此时王安石正推行变法，诗中'除''送''换'三个动词的推进，也暗含着改革旧政、开辟新局的雄心。",
        "notes": [
            {"word": "元日", "pinyin": "yuán rì", "meaning": "农历正月初一，春节"},
            {"word": "屠苏", "pinyin": "tú sū", "meaning": "一种用草药浸泡的酒，古人元日饮用"},
            {"word": "曈曈", "pinyin": "tóng tóng", "meaning": "太阳初升时明亮的样子"},
            {"word": "桃符", "pinyin": "táo fú", "meaning": "画有神像的桃木板，古人用来驱邪，是春联的前身"}
        ]
    },
]

# ---- New famous lines ----
new_lines = [
    {"id": next_line_id, "line": "十年生死两茫茫，不思量，自难忘。", "poem_id": next_id, "author": "苏轼", "category": "爱情"},
    {"id": next_line_id + 1, "line": "寻寻觅觅，冷冷清清，凄凄惨惨戚戚。", "poem_id": next_id + 1, "author": "李清照", "category": "愁思"},
    {"id": next_line_id + 2, "line": "此情可待成追忆，只是当时已惘然。", "poem_id": next_id + 2, "author": "李商隐", "category": "爱情"},
    {"id": next_line_id + 3, "line": "了却君王天下事，赢得生前身后名。可怜白发生！", "poem_id": next_id + 3, "author": "辛弃疾", "category": "壮志"},
    {"id": next_line_id + 4, "line": "明月松间照，清泉石上流。", "poem_id": next_id + 4, "author": "王维", "category": "山水"},
    {"id": next_line_id + 5, "line": "借问酒家何处有？牧童遥指杏花村。", "poem_id": next_id + 5, "author": "杜牧", "category": "生活"},
    {"id": next_line_id + 6, "line": "出淤泥而不染，濯清涟而不妖。", "poem_id": next_id + 6, "author": "周敦颐", "category": "品格"},
    {"id": next_line_id + 7, "line": "山不在高，有仙则名。水不在深，有龙则灵。", "poem_id": next_id + 7, "author": "刘禹锡", "category": "品格"},
    {"id": next_line_id + 8, "line": "飞流直下三千尺，疑是银河落九天。", "poem_id": next_id + 8, "author": "李白", "category": "山水"},
    {"id": next_line_id + 9, "line": "乱花渐欲迷人眼，浅草才能没马蹄。", "poem_id": next_id + 9, "author": "白居易", "category": "山水"},
    {"id": next_line_id + 10, "line": "零落成泥碾作尘，只有香如故。", "poem_id": next_id + 10, "author": "陆游", "category": "品格"},
    {"id": next_line_id + 11, "line": "稻花香里说丰年，听取蛙声一片。", "poem_id": next_id + 11, "author": "辛弃疾", "category": "田园"},
    {"id": next_line_id + 12, "line": "洛阳亲友如相问，一片冰心在玉壶。", "poem_id": next_id + 12, "author": "王昌龄", "category": "品格"},
    {"id": next_line_id + 13, "line": "何当共剪西窗烛，却话巴山夜雨时。", "poem_id": next_id + 13, "author": "李商隐", "category": "爱情"},
    {"id": next_line_id + 14, "line": "羌笛何须怨杨柳，春风不度玉门关。", "poem_id": next_id + 14, "author": "王之涣", "category": "边塞"},
    {"id": next_line_id + 15, "line": "南朝四百八十寺，多少楼台烟雨中。", "poem_id": next_id + 15, "author": "杜牧", "category": "怀古"},
    {"id": next_line_id + 16, "line": "小荷才露尖尖角，早有蜻蜓立上头。", "poem_id": next_id + 16, "author": "杨万里", "category": "山水"},
    {"id": next_line_id + 17, "line": "不要人夸好颜色，只留清气满乾坤。", "poem_id": next_id + 17, "author": "王冕", "category": "品格"},
    {"id": next_line_id + 18, "line": "千磨万击还坚劲，任尔东西南北风。", "poem_id": next_id + 18, "author": "郑燮", "category": "品格"},
    {"id": next_line_id + 19, "line": "千门万户曈曈日，总把新桃换旧符。", "poem_id": next_id + 19, "author": "王安石", "category": "生活"},
]

# ---- Apply ----
added_poems = 0
for p in new_poems:
    if p['id'] not in existing_ids:
        poems.append(p)
        existing_ids.add(p['id'])
        added_poems += 1

added_lines = 0
for l in new_lines:
    if l['id'] not in existing_line_ids:
        lines.append(l)
        existing_line_ids.add(l['id'])
        added_lines += 1

save(poems_path, poems)
save(lines_path, lines)
save(authors_path, authors)

print(f"Added: {added_poems} poems, {added_lines} lines, {len([a for a in new_authors if a['name'] not in existing_author_names])} authors")
print(f"Total: {len(poems)} poems, {len(lines)} lines, {len(authors)} authors")
