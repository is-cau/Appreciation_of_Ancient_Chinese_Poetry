import json
import os

base = r"D:\PythonCode\gushici\assets\data"

with open(os.path.join(base, "famous_lines.json"), encoding="utf-8") as f:
    lines = json.load(f)
with open(os.path.join(base, "poems.json"), encoding="utf-8") as f:
    poems = json.load(f)

line_notes = {
    1: [
        {"word": "樯橹", "pinyin": "qiáng lǔ", "meaning": "船桅杆与摇桨，借指曹操水军战船"},
        {"word": "酹", "pinyin": "lèi", "meaning": "以酒洒地表示祭奠"},
    ],
    2: [
        {"word": "婵娟", "pinyin": "chán juān", "meaning": "指月亮，形容月光明媚美好的样子"},
        {"word": "琼楼玉宇", "pinyin": "qióng lóu yù yǔ", "meaning": "美玉建成的楼宇，指月宫"},
    ],
    6: [
        {"word": "凌", "pinyin": "líng", "meaning": "登上"},
    ],
    7: [
        {"word": "鹜", "pinyin": "wù", "meaning": "野鸭"},
    ],
    9: [
        {"word": "雕栏玉砌", "pinyin": "diāo lán yù qì", "meaning": "雕花栏杆与玉石台阶，指华美宫殿"},
    ],
    13: [
        {"word": "鹊桥", "pinyin": "què qiáo", "meaning": "传说七夕喜鹊为牛郎织女搭起的桥"},
    ],
    18: [
        {"word": "孤帆远影碧空尽", "pinyin": "gū fān yuǎn yǐng bì kōng jìn", "meaning": ""},
    ],
    19: [
        {"word": "侧畔", "pinyin": "cè pàn", "meaning": "旁边"},
    ],
    24: [
        {"word": "黄河之水天上来", "pinyin": "huáng hé zhī shuǐ tiān shàng lái", "meaning": ""},
    ],
    25: [
        {"word": "大漠孤烟直", "pinyin": "dà mò gū yān zhí", "meaning": ""},
    ],
    26: [
        {"word": "捷", "pinyin": "jié", "meaning": "胜利"},
        {"word": "襟", "pinyin": "jīn", "meaning": "衣襟"},
    ],
    27: [
        {"word": "伊", "pinyin": "yī", "meaning": "她，指心上人"},
        {"word": "憔悴", "pinyin": "qiáo cuì", "meaning": "瘦弱不堪、面色不好"},
    ],
    28: [
        {"word": "灵犀", "pinyin": "líng xī", "meaning": "传说犀牛角有白纹通两端，比喻两心相通"},
    ],
    29: [
        {"word": "梨花", "pinyin": "lí huā", "meaning": "此处用作比喻：用春日梨花喻北地冬雪"},
    ],
    30: [
        {"word": "抖擞", "pinyin": "dǒu sǒu", "meaning": "振作精神"},
    ],
    31: [
        {"word": "蓑", "pinyin": "suō", "meaning": "用草或棕编成的雨衣"},
        {"word": "笠", "pinyin": "lì", "meaning": "用竹篾或草编的斗笠"},
    ],
    34: [
        {"word": "潭", "pinyin": "tán", "meaning": "深水池"},
    ],
    37: [
        {"word": "蚕", "pinyin": "cán", "meaning": "蚕虫"},
        {"word": "炬", "pinyin": "jù", "meaning": "蜡烛"},
    ],
    38: [
        {"word": "祭", "pinyin": "jì", "meaning": "祭祀"},
        {"word": "乃翁", "pinyin": "nǎi wēng", "meaning": "你们的父亲"},
    ],
    39: [
        {"word": "溅", "pinyin": "jiàn", "meaning": "迸射"},
        {"word": "簪", "pinyin": "zān", "meaning": "古代束发的首饰"},
    ],
    40: [
        {"word": "酥", "pinyin": "sū", "meaning": "酥油，比喻细雨润泽如酥"},
    ],
    41: [
        {"word": "卿", "pinyin": "qīng", "meaning": "对人的尊称"},
        {"word": "扇", "pinyin": "shàn", "meaning": "扇子"},
    ],
    42: [
        {"word": "猿", "pinyin": "yuán", "meaning": "猿猴"},
    ],
    44: [
        {"word": "杰", "pinyin": "jié", "meaning": "豪杰"},
        {"word": "雄", "pinyin": "xióng", "meaning": "英雄"},
    ],
    45: [
        {"word": "沧海", "pinyin": "cāng hǎi", "meaning": "大海"},
        {"word": "巫山", "pinyin": "wū shān", "meaning": "巫山云雨，典出宋玉《高唐赋》"},
    ],
    46: [
        {"word": "茱萸", "pinyin": "zhū yú", "meaning": "古时重阳节登高佩戴的香草"},
    ],
    47: [
        {"word": "潭", "pinyin": "tán", "meaning": "深水池"},
        {"word": "汪伦", "pinyin": "wāng lún", "meaning": "李白朋友的名字"},
    ],
    48: [
        {"word": "等闲", "pinyin": "děng xián", "meaning": "随便、轻易"},
    ],
    50: [
        {"word": "疏影横斜", "pinyin": "shū yǐng héng xié", "meaning": "稀疏的梅枝倒映在水中"},
        {"word": "暗香", "pinyin": "àn xiāng", "meaning": "梅花的幽香"},
    ],
    51: [
        {"word": "枯藤", "pinyin": "kū téng", "meaning": "干枯的藤蔓"},
        {"word": "断肠", "pinyin": "duàn cháng", "meaning": "形容极度悲伤"},
    ],
    53: [
        {"word": "醉卧沙场", "pinyin": "zuì wò shā chǎng", "meaning": "醉倒在沙场上"},
    ],
    56: [
        {"word": "萧瑟", "pinyin": "xiāo sè", "meaning": "形容风吹叶动的声音，引申为凄凉"},
    ],
    57: [
        {"word": "蓑", "pinyin": "suō", "meaning": "草编雨衣"},
        {"word": "任", "pinyin": "rèn", "meaning": "任凭"},
    ],
    58: [
        {"word": "逆旅", "pinyin": "nì lǚ", "meaning": "客栈、旅店"},
    ],
    60: [
        {"word": "盈盈", "pinyin": "yíng yíng", "meaning": "清澈的样子"},
        {"word": "脉脉", "pinyin": "mò mò", "meaning": "默默地用眼神表达情意"},
    ],
}

poem_notes = {
    1: [
        {"word": "樯橹", "pinyin": "qiáng lǔ", "meaning": "船桅杆与摇桨，借指水军战船"},
        {"word": "酹", "pinyin": "lèi", "meaning": "以酒洒地表示祭奠"},
        {"word": "纶巾", "pinyin": "guān jīn", "meaning": "古代用青丝带做的头巾"},
        {"word": "故垒", "pinyin": "gù lěi", "meaning": "古代的军营遗址"},
    ],
    2: [
        {"word": "婵娟", "pinyin": "chán juān", "meaning": "指月亮"},
        {"word": "琼楼玉宇", "pinyin": "qióng lóu yù yǔ", "meaning": "美玉建成的楼宇，指月宫"},
        {"word": "绮户", "pinyin": "qǐ hù", "meaning": "雕花的窗户"},
        {"word": "宫阙", "pinyin": "gōng què", "meaning": "宫殿"},
    ],
    3: [
        {"word": "干戈", "pinyin": "gān gē", "meaning": "古代兵器，借指战争"},
        {"word": "寥落", "pinyin": "liáo luò", "meaning": "稀疏、稀少"},
        {"word": "飘絮", "pinyin": "piāo xù", "meaning": "飘飞的柳絮"},
        {"word": "惶恐", "pinyin": "huáng kǒng", "meaning": "恐惧不安；这里同时是地名（惶恐滩）"},
        {"word": "零丁", "pinyin": "líng dīng", "meaning": "孤单；这里同时是地名（零丁洋）"},
        {"word": "汗青", "pinyin": "hàn qīng", "meaning": "史册"},
    ],
    4: [
        {"word": "城阙", "pinyin": "chéng què", "meaning": "京城宫殿，这里指长安"},
        {"word": "宦游", "pinyin": "huàn yóu", "meaning": "为做官而四处奔走"},
        {"word": "歧路", "pinyin": "qí lù", "meaning": "分岔的路口"},
    ],
    5: [
        {"word": "金樽", "pinyin": "jīn zūn", "meaning": "金制酒杯"},
        {"word": "馔玉", "pinyin": "zhuàn yù", "meaning": "美食佳肴"},
        {"word": "恣欢谑", "pinyin": "zì huān xuè", "meaning": "尽情欢笑取乐"},
        {"word": "径须", "pinyin": "jìng xū", "meaning": "只管、尽管"},
        {"word": "裘", "pinyin": "qiú", "meaning": "皮衣"},
    ],
    6: [
        {"word": "岱宗", "pinyin": "dài zōng", "meaning": "泰山的尊称"},
        {"word": "曾云", "pinyin": "céng yún", "meaning": "层云，曾通\"层\""},
        {"word": "决眦", "pinyin": "jué zì", "meaning": "睁大眼睛"},
        {"word": "凌绝顶", "pinyin": "líng jué dǐng", "meaning": "登上最高峰"},
    ],
    7: [
        {"word": "绣闼", "pinyin": "xiù tà", "meaning": "雕饰华美的小门"},
        {"word": "雕甍", "pinyin": "diāo méng", "meaning": "雕饰的屋脊"},
        {"word": "闾阎", "pinyin": "lǘ yán", "meaning": "里巷的门，泛指居民"},
        {"word": "舸舰", "pinyin": "gě jiàn", "meaning": "大船"},
        {"word": "舳", "pinyin": "zhú", "meaning": "船尾"},
        {"word": "弥津", "pinyin": "mí jīn", "meaning": "布满渡口"},
        {"word": "鹜", "pinyin": "wù", "meaning": "野鸭"},
        {"word": "彭蠡", "pinyin": "péng lǐ", "meaning": "鄱阳湖古名"},
    ],
    9: [
        {"word": "雕栏玉砌", "pinyin": "diāo lán yù qì", "meaning": "雕花栏杆与玉石台阶，指华美宫殿"},
        {"word": "朱颜", "pinyin": "zhū yán", "meaning": "红润的面容，指美丽的容颜"},
    ],
    11: [
        {"word": "鹳雀楼", "pinyin": "guàn què lóu", "meaning": "古代名楼，位于山西"},
    ],
    13: [
        {"word": "纤云", "pinyin": "xiān yún", "meaning": "纤细的云彩"},
        {"word": "迢迢", "pinyin": "tiáo tiáo", "meaning": "形容遥远"},
        {"word": "暗度", "pinyin": "àn dù", "meaning": "悄悄渡过"},
    ],
    19: [
        {"word": "巴山楚水", "pinyin": "bā shān chǔ shuǐ", "meaning": "刘禹锡被贬之地"},
        {"word": "凄凉", "pinyin": "qī liáng", "meaning": "悲凉"},
        {"word": "烂柯人", "pinyin": "làn kē rén", "meaning": "传说王质上山砍柴见仙人下棋，归家已百年"},
    ],
    20: [
        {"word": "三春晖", "pinyin": "sān chūn huī", "meaning": "春日阳光，喻深厚的母爱"},
    ],
    24: [
        {"word": "属国", "pinyin": "shǔ guó", "meaning": "附属之国"},
        {"word": "居延", "pinyin": "jū yán", "meaning": "古地名，在今甘肃"},
        {"word": "征蓬", "pinyin": "zhēng péng", "meaning": "随风飘飞的蓬草，比喻漂泊"},
        {"word": "燕然", "pinyin": "yān rán", "meaning": "山名，今蒙古杭爱山"},
    ],
    25: [
        {"word": "祠堂", "pinyin": "cí táng", "meaning": "供奉祖先或先贤的庙堂"},
        {"word": "锦官城", "pinyin": "jǐn guān chéng", "meaning": "成都别称"},
        {"word": "频烦", "pinyin": "pín fán", "meaning": "频繁、多次"},
        {"word": "捷", "pinyin": "jié", "meaning": "胜利"},
    ],
    26: [
        {"word": "伫倚", "pinyin": "zhù yǐ", "meaning": "久久地依靠"},
        {"word": "黯黯", "pinyin": "àn àn", "meaning": "幽暗的样子"},
        {"word": "凭阑", "pinyin": "píng lán", "meaning": "靠着栏杆"},
        {"word": "拟把", "pinyin": "nǐ bǎ", "meaning": "想要"},
        {"word": "憔悴", "pinyin": "qiáo cuì", "meaning": "瘦弱不堪"},
    ],
    27: [
        {"word": "灵犀", "pinyin": "líng xī", "meaning": "传说犀牛角有白纹通两端，比喻两心相通"},
        {"word": "射覆", "pinyin": "shè fù", "meaning": "古代游戏，猜被覆盖物"},
        {"word": "兰台", "pinyin": "lán tái", "meaning": "唐代秘书省的别称"},
    ],
    28: [
        {"word": "瀚海阑干", "pinyin": "hàn hǎi lán gān", "meaning": "沙漠纵横交错"},
        {"word": "羌笛", "pinyin": "qiāng dí", "meaning": "羌族乐器"},
        {"word": "辕门", "pinyin": "yuán mén", "meaning": "军营之门"},
        {"word": "掣", "pinyin": "chè", "meaning": "拉、扯"},
    ],
    30: [
        {"word": "蓑笠翁", "pinyin": "suō lì wēng", "meaning": "披蓑戴笠的老人"},
    ],
    32: [
        {"word": "浔阳", "pinyin": "xún yáng", "meaning": "地名，今江西九江"},
        {"word": "荻花", "pinyin": "dí huā", "meaning": "荻草开的花，秋日江边常见"},
        {"word": "瑟瑟", "pinyin": "sè sè", "meaning": "形容微风的声音"},
        {"word": "唧唧", "pinyin": "jī jī", "meaning": "叹息声"},
    ],
    33: [
        {"word": "蒌蒿", "pinyin": "lóu hāo", "meaning": "一种水边野草，可食"},
        {"word": "芦芽", "pinyin": "lú yá", "meaning": "芦苇的嫩芽"},
        {"word": "河豚", "pinyin": "hé tún", "meaning": "一种鱼，肉味鲜美但有毒"},
    ],
    35: [
        {"word": "元知", "pinyin": "yuán zhī", "meaning": "本来就知道"},
        {"word": "九州", "pinyin": "jiǔ zhōu", "meaning": "古代中国的代称"},
        {"word": "乃翁", "pinyin": "nǎi wēng", "meaning": "你们的父亲"},
    ],
    36: [
        {"word": "搔", "pinyin": "sāo", "meaning": "用手抓"},
        {"word": "簪", "pinyin": "zān", "meaning": "古代男子束发的饰物"},
        {"word": "浑欲", "pinyin": "hún yù", "meaning": "简直要"},
    ],
    37: [
        {"word": "酥", "pinyin": "sū", "meaning": "比喻细雨润泽如酥油"},
        {"word": "皇都", "pinyin": "huáng dū", "meaning": "京城"},
    ],
    38: [
        {"word": "悲画扇", "pinyin": "bēi huà shàn", "meaning": "典出班婕妤《怨歌行》，以秋扇被弃比喻爱情失意"},
        {"word": "骊山", "pinyin": "lí shān", "meaning": "山名，唐玄宗与杨贵妃曾游骊山"},
        {"word": "薄幸", "pinyin": "bó xìng", "meaning": "薄情、负心"},
        {"word": "锦衣郎", "pinyin": "jǐn yī láng", "meaning": "指唐玄宗"},
    ],
    40: [
        {"word": "童子", "pinyin": "tóng zǐ", "meaning": "小书童"},
    ],
    41: [
        {"word": "人杰", "pinyin": "rén jié", "meaning": "人中豪杰"},
        {"word": "鬼雄", "pinyin": "guǐ xióng", "meaning": "鬼中英雄"},
    ],
    43: [
        {"word": "茱萸", "pinyin": "zhū yú", "meaning": "古时重阳节登高佩戴的香草"},
    ],
    44: [
        {"word": "踏歌", "pinyin": "tà gē", "meaning": "古时一边踏着节拍一边唱歌的送别方式"},
        {"word": "潭", "pinyin": "tán", "meaning": "深水池"},
    ],
    45: [
        {"word": "潇潇", "pinyin": "xiāo xiāo", "meaning": "形容雨势"},
        {"word": "靖康", "pinyin": "jìng kāng", "meaning": "北宋年号，靖康之耻指金兵掳走二帝"},
        {"word": "贺兰山", "pinyin": "hè lán shān", "meaning": "山名，在今宁夏"},
        {"word": "胡虏", "pinyin": "hú lǔ", "meaning": "古代对北方少数民族的贬称"},
        {"word": "天阙", "pinyin": "tiān què", "meaning": "天宫，借指朝廷"},
    ],
    47: [
        {"word": "暄妍", "pinyin": "xuān yán", "meaning": "明丽、温暖艳丽"},
        {"word": "粉蝶", "pinyin": "fěn dié", "meaning": "白蝴蝶"},
        {"word": "微吟", "pinyin": "wēi yín", "meaning": "低声吟咏"},
        {"word": "檀板", "pinyin": "tán bǎn", "meaning": "檀木制的拍板，乐器"},
    ],
    48: [
        {"word": "枯藤", "pinyin": "kū téng", "meaning": "干枯的藤蔓"},
        {"word": "断肠人", "pinyin": "duàn cháng rén", "meaning": "形容极度悲伤的人"},
    ],
    49: [
        {"word": "亭台", "pinyin": "tíng tái", "meaning": "亭子和楼台"},
        {"word": "香径", "pinyin": "xiāng jìng", "meaning": "花间小路"},
    ],
    50: [
        {"word": "夜光杯", "pinyin": "yè guāng bēi", "meaning": "用美玉制成的酒杯"},
        {"word": "琵琶", "pinyin": "pí pá", "meaning": "弹拨乐器"},
    ],
    52: [
        {"word": "易水", "pinyin": "yì shuǐ", "meaning": "河名，在今河北易县"},
        {"word": "蛟宫", "pinyin": "jiāo gōng", "meaning": "传说中蛟龙居所"},
    ],
    53: [
        {"word": "吟啸", "pinyin": "yín xiào", "meaning": "吟咏长啸"},
        {"word": "芒鞋", "pinyin": "máng xié", "meaning": "草鞋"},
        {"word": "蓑", "pinyin": "suō", "meaning": "蓑衣"},
        {"word": "料峭", "pinyin": "liào qiào", "meaning": "形容微寒"},
        {"word": "萧瑟", "pinyin": "xiāo sè", "meaning": "形容凄凉"},
    ],
    54: [
        {"word": "改火", "pinyin": "gǎi huǒ", "meaning": "古代钻木取火，四季换不同木材，借指一年"},
        {"word": "古井", "pinyin": "gǔ jǐng", "meaning": "比喻心境平静"},
        {"word": "秋筠", "pinyin": "qiū yún", "meaning": "秋天的竹子，喻有节操"},
        {"word": "翠眉颦", "pinyin": "cuì méi pín", "meaning": "美人皱眉"},
        {"word": "逆旅", "pinyin": "nì lǚ", "meaning": "客栈、旅店"},
    ],
    55: [
        {"word": "黄金甲", "pinyin": "huáng jīn jiǎ", "meaning": "金黄色的盔甲，喻满城菊花"},
    ],
    56: [
        {"word": "牵牛星", "pinyin": "qiān niú xīng", "meaning": "即牛郎星"},
        {"word": "皎皎", "pinyin": "jiǎo jiǎo", "meaning": "明亮的样子"},
        {"word": "河汉", "pinyin": "hé hàn", "meaning": "银河"},
        {"word": "擢", "pinyin": "zhuó", "meaning": "伸出、抬起"},
        {"word": "札札", "pinyin": "zhá zhá", "meaning": "织布机的声音"},
        {"word": "杼", "pinyin": "zhù", "meaning": "织布梭子"},
        {"word": "盈盈", "pinyin": "yíng yíng", "meaning": "清澈"},
        {"word": "脉脉", "pinyin": "mò mò", "meaning": "默默地用眼神表达情意"},
    ],
    57: [
        {"word": "梧桐", "pinyin": "wú tóng", "meaning": "树名，秋天落叶常入诗"},
    ],
    58: [
        {"word": "渚", "pinyin": "zhǔ", "meaning": "水中小块陆地"},
        {"word": "萧萧", "pinyin": "xiāo xiāo", "meaning": "形容落叶声"},
        {"word": "繁霜鬓", "pinyin": "fán shuāng bìn", "meaning": "鬓发如霜密布"},
        {"word": "潦倒", "pinyin": "liáo dǎo", "meaning": "失意、落魄"},
        {"word": "浊酒", "pinyin": "zhuó jiǔ", "meaning": "粗酿的酒，劣酒"},
    ],
    60: [
        {"word": "枫桥", "pinyin": "fēng qiáo", "meaning": "桥名，在苏州城外"},
        {"word": "渔火", "pinyin": "yú huǒ", "meaning": "渔船上的灯火"},
        {"word": "姑苏", "pinyin": "gū sū", "meaning": "苏州古称"},
        {"word": "寒山寺", "pinyin": "hán shān sì", "meaning": "寺名，在苏州枫桥旁"},
    ],
}

for line in lines:
    if line["id"] in line_notes:
        line["notes"] = line_notes[line["id"]]

for poem in poems:
    if poem["id"] in poem_notes:
        poem["notes"] = poem_notes[poem["id"]]

with open(os.path.join(base, "famous_lines.json"), "w", encoding="utf-8") as f:
    json.dump(lines, f, ensure_ascii=False, indent=2)
with open(os.path.join(base, "poems.json"), "w", encoding="utf-8") as f:
    json.dump(poems, f, ensure_ascii=False, indent=2)

print(f"Notes added: {len(line_notes)} lines, {len(poem_notes)} poems")
