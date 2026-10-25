# Rules for coicop_food.codes(). Same format as 05_Furnishings/coicop/rules.py:
#   (code, name regex, category regex, unless regex, stores, note)
# Regexes run on normalized text (lower case, Turkish letters folded to ASCII,
# punctuation turned into spaces) and every alternative starts at a word; add
# \b at the end where a longer word must not match ("un\b" is flour, "unlu" is
# not; "karabiber\b" is pepper, "karabiberli gouda" is cheese). The first
# matching rule wins, so prepared and composite products come before their
# ingredients: "domates salcasi" before "domates", "cikolatali gofret" before
# "cikolata", "meyve suyu" before the fruit.
#
# FOOD runs first unless the name has a NON_FOOD word. MARKET covers the
# non-food shelves of a supermarket that group 05's rules miss; after it the
# product goes to group 05's coicop package, and otherwise gets 0.

# Names with these words are not food; they skip the FOOD rules.
NON_FOOD = (
    r"deterjan|yumusatici|camasir|bulasik|sabun\b|sabunu|sivi sabun|sampuan|sac kremi|sac boya|sac spreyi|"
    r"dis macun|d macunu|dis firca|agiz bakim|agiz calkalama|deodorant|deo\b|roll on|parfum|edt\b|edp\b|kolonya|"
    r"tiras|jilet|hijyenik|ped\b|pedi\b|tampon|bebek bezi|hasta bezi|islak mendil|islak havlu|kagit havlu|"
    r"tuvalet kagid|pecete|mendil|cop torba|cop poset|buzdolabi poset|strec|aluminyum folyo|folyo\b|"
    r"pisirme kagid|temizleyici|temizlik|temizleme|cam sil|yuzey|camasir suyu|kirec|ariel\b|omo\b|persil|fairy\b|"
    r"finish\b|pril\b|domestos|cif\b|asperox|yumos|vernel|kedi\b(?! dili)|kopek|kus yemi|akvaryum|kum\b|"
    r"oyuncak|pil\b|piller|ampul|mum\b|ruj\b|oje\b|maskara|fondoten|makyaj|losyon|vucut|el kremi|"
    r"yuz kremi|nemlendirici|gunes kremi|dus jeli|agda|pamuk|kulak cubu|tarak\b|sunger|eldiven|kova\b|"
    r"paspas|copluk|saklama kab|kibrit|cakmak|kokulu|oda kokusu|bardagi|bardak seti|kasigi|catal|bicak|"
    r"tabagi|tabak\b|tencere|tava\b(?! (ekme|peynir))|caydanlik|cezve|termos|fincan\b(?! poset)|fincani\b|kupa\b|makinesi|biberon\b(?! \d)|emzik|"
    r"serum\b|tarama|sapli\b|prezervatif|bebek bakim|tuy dokucu|sac jole|sac kopu|fon suyu|haşere|hasere|"
    r"sinek|bocek|raid\b|vaselin|vaseline|krem\b.*\b(ml|spf)\b"
)

FOOD = [
    # --- Alcohol and tobacco (group 02) ---
    ("0211001", r"raki\b|rakisi", "", r"rakili|kadeh", "", "raki"),
    ("0211002", r"votka|vodka", "", "", "", "vodka"),
    ("0211006", r"viski|whisky|whiskey", "", "", "", "whisky"),
    ("0212101", r"sarap|sarabi", "", r"sirke|kadeh|acacak", "", "wine"),
    ("0213001", r"bira\b|birasi|efes pilsen|tuborg|carlsberg|bomonti|heineken|beck s", "", r"alkolsuz|maya", "", "beer"),
    ("0230101", r"sigara\b|sigarasi|marlboro|parliament|winston|lucky strike|tekel 2000|samsun 216", "", r"tabla|filtre|sargi|kagit", "", "cigarettes"),

    # --- Infant food ---
    ("0119212", r"bebek mama|devam sutu|bebek sutu|bebe mama|kavanoz mama|kasik mama|tahilli bebek|aptamil|bebelac|"
                r"nan optipro|humana\b|sma\b|bebivita|hero baby|hipp\b", "", "", "", "infant formula and baby food"),

    # --- Desserts, ice cream, milk drinks (before chocolate, fruit and milk) ---
    ("0119904", r"puding tozu|pudingi toz|tatli tozu|toz tatli|krem santi|jole\b|jelatin|kek karisim|kek tozu|pasta kremasi|"
                r"krema tozu|sutlac tozu|muhallebi tozu|cheesecake karisim|kazandibi tozu|keskul tozu|hazir tatli karisim|"
                r"brownie karisim|pankek karisim|waffle karisim|irmik tatlisi karisim|toz krem|salep\b|toz salep|glazur|"
                r"toz karisim|tatli karisim|yap toz|susleme|oetker\b.*(puding|muhallebi|sutlac)|piyale\b",
                "", r"seker", "", "instant dessert powders"),
    ("0118601", r"dondurma|magnum|cornetto|carte d or|cartedor|carte dor|maras usulu|algida|viennetta|max\b.*(cubuk|kase)|"
                r"panda\b|golf\b|twister|freedo|karpedo|mado\b|nogger|nestor\b|plombir|vienetta", "", r"kulahi\b|kabi|kasigi|aromali sut", "", "ice cream"),
    ("0114701", r"sutlac|puding|muhallebi|kazandibi|keskul|tavuk gogsu|supangle|profiterol|tiramisu|magnolia|trilece|"
                r"krem karamel|panna cotta|kup tatli|asure|tavukgogsu", "", r"tozu|toz\b|karisim", "", "ready-to-eat milk desserts"),
    ("0114703", r"(cikolatali|cilekli|muzlu|kakaolu|vanilyali|karamelli|biskuvili|aromali) sut|"
                r"sut (cikolatali|cilekli|muzlu|kakaolu)|milkshake|milk shake|sutlu icecek|soguk kahve|ice coffee|iced coffee|"
                r"latte\b|frappe|kakaolu icecek|protein shake|protein icecegi|sutlu kahve icecek", "", r"latte (dolgulu|cikolata)|nescafe|jacobs|kahve dunyasi", "",
                "flavoured milk drinks"),

    # --- Coffee, tea, soft drinks, water, raising agents ---
    ("0122012", r"granul kahve|hazir kahve|3u 1 arada|3 u 1 arada|3 in 1|2si 1 arada|2 si 1 arada|2 in 1|nescafe|jacobs\b.*\bgold|"
                r"kahve kremasi|kahve beyazlatici|coffee mate", "", r"filtre|cekirdek", "", "instant coffee"),
    ("0122011", r"turk kahvesi|filtre kahve|cekirdek kahve|espresso|kahve\b|kahvesi|kapsul kahve|cappuccino|americano|mocha",
                "", r"kupa|makine|kahveli (gofret|kek|biskuvi|cikolata)", "", "coffee"),
    ("0123034", r"ice tea|icetea|ice tee|buzlu cay|soguk cay|fuse tea|lipton ice|buzlu cayi", "", "", "", "iced tea"),
    ("0123021", r"cay\b|cayi\b|caylar|yesil cay|bitki cay|ihlamur|adacayi|papatya|kusburnu|rezene|demlik poset|bardak poset|"
                r"earl grey|caykur|dogadan|lipton|ahmad|tirebolu|altinbas\b|ofcay|melisa|hibiskus|ekinezya|form cayi|english breakfast",
                "", r"cay saati|kurabiye|kek\b", "", "tea"),
    ("0119902", r"maya\b|mayasi|kabartma tozu|karbonat|yemek sodasi|vanilin|instant maya|kuru maya|yas maya|eksi maya", "", r"bira", "",
                "raising agents"),
    ("0121001", r"meyve suyu|nektar|nektari|% 100|portakal suyu|elma suyu|visne suyu|nar suyu|domates suyu|seftali suyu|"
                r"kayisi suyu|uzum suyu|ananas suyu|mango suyu|havuc suyu|smoothie|cappy\b|dimes\b|tamek.*suyu|meyli\b",
                "", "", "", "fruit juice"),
    ("0126003", r"kola\b|cola\b|coca|pepsi|cola turka|coke\b", "", r"kolay|kolajen|cikolata", "", "cola"),
    ("0126002", r"gazoz|gazli icecek|limonata|enerji icecegi|red bull|redbull|monster\b|burn\b|uludag frutti|fanta|sprite|yedigun|7up|"
                r"salgam|tonik\b|meyveli soda|aromali su|aromali maden|meyveli maden|soda.*(limon|elma|karpuz|nar|mandalina|cilek|ananas)|"
                r"schweppes|fruko|uludag gazoz|elmali gazoz|alkolsuz bira|malt icecegi|boza|sira\b|kombucha|"
                r"spor icecegi|powerade|izotonik|icecek\b|icecegi\b", "", r"sakiz|bitkisel|yulaf|badem|soya|sut\b|barista", "", "soft drinks"),
    ("0125002", r"maden suyu|soda\b|sodasi|mineralli|sade soda|beypazari|kizilay|uludag premium|perrier|san pellegrino|"
                r"sirma soda|madensuyu", "", r"yemek sodasi|karbonat|kurusu", "", "mineral water and soda"),
    ("0125001", r"su\b|kaynak suyu|icme suyu|memba suyu|damacana|pet su\b|dogal su\b|cam sise su\b|hayat su\b|erikli|pinar su\b|"
                r"nestle pure life|saka\b|kristal su\b|abant su\b|hamidiye", "", r"maden|soda|aromali|meyveli", "",
                "bottled water"),

    # --- Bars, wafers, crackers, biscuits (before ready meals and chocolate) ---
    ("0111401", r"(protein|proteinli|ezmeli|meyve|tahil|granola|yulaf|fit|kuruyemis|findikli|bademli|fistikli|meyveli|hurmali|enerji) bar\b|"
                r"bar\b.*(protein|tahil|yulaf|granola|meyve)", "", "", "", "cereal bars"),
    ("0111396", r"gofret|wafer|kitkat|kit kat|tadelle|dido\b|cokonat|biscolata.*gofret", "", r"dondurma", "", "wafer"),
    ("0111394", r"kraker|krakeri|galeta|grissini|grissuno|pretzel|tuzlu cubuk|kriker|etimek|cubuk\b.*(susam|tuzlu)|krispi|crax|ritz\b|"
                r"tuc\b|pirinc patlagi|misir ve pirinc patlagi|beypazari kurusu", "", "", "", "crackers"),
    ("0111393", r"biskuvi|biskuvisi|kurabiye|kurabiyesi|petibor|pti bor|cookie|halley\b|biskrem|burcak|hanimeller|oreo|"
                r"cokoprens|negro\b|bebe biskuvi|ulker bebe|kremali biskuvi|eti cin|ulker cizi|cizi\b|crispy cookie|"
                r"saklikoy|eti puf|gong\b|kedi dili|kek biskuvi|probis|rondo\b|cocostar|coco star", "", r"yogurt|yogurdu|puding|dondurma|sut\b", "", "biscuits"),

    # --- Ready meals, soups, sauces ---
    ("0119192", r"su boregi|borek|boregi\b|milfoy|sigara boregi|kol boregi|gul boregi", "", r"yufkasi|yufka\b|ucgen yufka", "", "su boregi and pastries"),
    ("0119145", r"pizza|pizzasi|lahmacun|pide\b.*(kiymali|kasarli|karisik|sucuklu)|(kiymali|kasarli|karisik|sucuklu) pide",
                "", r"sosu|hamuru|tasi|kesici|baharat", "", "pizza and pide"),
    ("0119161", r"corba|corbasi|bulyon|tavuk suyu|et suyu|kemik suyu|sebze suyu tablet", "", r"kase|kasesi|tasi", "", "instant soups"),
    ("0119195", r"hazir yemek|cig kofte|manti\b|mantisi|sarma\b|sarmasi|dolma\b|dolmasi|humus|haydari|meze\b|mezesi|acili ezme|"
                r"ezme\b|pilavi\b|pilav\b|konserve yemek|kuru fasulye yemegi|tantuni|kumpir|tost\b|sandvic|wrap\b|"
                r"burrito|mercimek koftesi|imam bayildi|turlu|zeytinyagli|guvec|noodle|ramen|hazir eriste|salatasi\b|rus salatasi|"
                r"amerikan salatasi|tabule|kisir|falafel|pilaki|pane sebze|sebze kofte|gozleme|katmer|pisi\b|bazlama.*(peynir|patates)",
                "", r"baharati|harci|karisimi\b|kalibi|kabi|biskuvi|makarna|peynir|ekmegi|ekmek\b|kek\b|biber", "", "other ready meals"),
    ("0112593", r"kofte|koftesi|kavurma|doner\b|kebap|kebab|kokorec|icli kofte|hamburger\b|burger\b|kasap kofte|izgara kofte|"
                r"kadinbudu|arnavut cigeri", "", r"baharati|harci|tavuk|pilic|hindi|ekmegi|sos\b|sosu|presi|kalibi|peynir|bulgur|koftelik|sut\b|kek\b|cikolata|balli", "", "prepared meat dishes"),
    ("0112590", r"nugget|snitzel|schnitzel|sinitzel|tavuk doner|pilic doner|tavuk kofte|pilic kofte|tavuk burger|crispy|citir tavuk|"
                r"popcorn tavuk|tavuk pane|pilic pane|(pilic|tavuk)\b.*\b(doner|kebap|burger|kaplamali)|kanat sos|tavuk sote|hazir tavuk|tavuk kavurma|corn dog|tavuk (fume|kizartma)",
                "", r"baharati|harci|sos\b|sosu|cookie", "", "prepared poultry dishes"),
    ("0119397", r"mayonez|mayonnaise|mayo\b", "", "", "", "mayonnaise"),
    ("0119393", r"sirke|sirkesi|nar eksi|limon sosu|limon suyu|balzamik|balsamik", "", r"sirkeli (cips|kraker)", "", "vinegar, lemon sauce"),
    ("0117995", r"salca|salcasi|domates puresi|domates rendesi|domates rende|rende domates|rendelenmis domates", "", "", "", "tomato paste"),
    ("0119396", r"ketcap|ketchup|hardal|barbeku sos|aci sos|aci sosu|burger sos|ranch|soya sos|teriyaki|pesto|"
                r"chili sos|sriracha|tabasco|salsa sos|makarna sosu|pizza sosu|domates sosu|kori sos|sarimsakli sos|sos\b|sosu\b",
                "", r"kase|kasesi|sosluk|biberon|soslu|cips|cipsi|aromali", "", "ketchup and other sauces"),
    ("0117992", r"tursu|tursusu|kornison|jalapeno|kapari", "", r"suyu\b.*(salgam)", "", "pickles"),
    ("0117476", r"zeytin\b|zeytini|zeytinler|zeytin ezmesi|gemlik|marmarabirlik", "", r"zeytinyag|zeytin yag|yagi\b|sabun", "", "table olives"),
    ("0117998", r"cips|cipsi|doritos|lays\b|lay s|ruffles|pringles|cheetos|patlamis misir|popcorn|misir cerez|misir patlagi|"
                r"cerezza|tirtil|patos\b|soslu misir|nacho|chips|cin misir|patlayan misir|cerezos", "", "", "", "chips"),
    ("0113315", r"ton balik|ton baligi|konserve.*(balik|sardalya|uskumru|hamsi|somon)|(sardalya|uskumru|hamsi) (konserve|yagli|soslu)|"
                r"ringa|balik konserve|ton\b.*(yagli|zeytinyagli|su\b)|dardanel|baltik|ton fileto", "", "", "", "canned fish"),
    ("0117923", r"garnitur|karisik sebze|dondurulmus|haslanmis|kozlenmis|koz biber|konserve\b|konservesi|tatli misir|misir tanesi|"
                r"patates kizartmas|parmak patates|elma dilim patates|kibrit patates", "", r"balik|tavuk|pilic|dondurma|hamsi|levrek|"
                r"cipura|somon|karides|kalamar|midye|meyve|cilek|pizza|borek|kofte|manti|yemek", "", "canned and frozen vegetables"),

    # --- Spreads and sweets ---
    ("0118593", r"nutella|findik kremasi|kakaolu findik kremasi|surulebilir cikolata|cikolata kremasi|sarelle|nucrema|cokokrem",
                "", r"biskuvi|gofret|kek\b|kruvasan|dolgulu", "", "chocolate spread"),
    ("0118401", r"findik ezmesi|fistik ezmesi|fistigi ezmesi|badem ezmesi|fistik kremasi|peanut butter", "", "", "", "hazelnut and nut paste"),
    ("0118408", r"tahin\b|tahini\b", "", r"helva", "", "tahini"),
    ("0118397", r"pekmez|pekmezi", "", "", "", "molasses"),
    ("0118391", r"recel|receli|marmelat|konfitur", "", "", "", "jam"),
    ("0118313", r"bal\b|bali\b|petek bal|suzme bal|cicek bali|kestane bali|cam bali|ballar", "", r"balik|balkabag|balsam", "", "honey"),
    ("0118916", r"helva|helvasi|pismaniye", "", "", "", "halva"),
    ("0118991", r"lokum|cezerye|pestil|kome\b", "", r"lokumlu seker", "", "Turkish delight"),
    ("0118994", r"sakiz\b|sakizi\b|vivident|falim|first\b|orbit\b|hollywood", "", r"sakizli|damla sakizli|sakiz kabagi", "", "chewing gum"),
    ("0118121", r"toz seker|esmer seker|pudra sekeri|kristal seker|hindistan cevizi sekeri|stevia|tatlandirici|sakarin|fruktoz|glikoz|"
                r"seker\b.*\b\d+ ?(kg|kilo)\b|seker\b.*\b(1000|2000|3000|5000) ?(g|gr)\b", "", r"sekerleme|sekersiz|sekerli|aromali", "",
                "granulated sugar"),
    ("0118122", r"kup seker|kesme seker|seker kup|cubuk seker", "", "", "", "sugar cubes"),
    ("0118995", r"akide|lolipop|jelibon|bonbon|olips|yupo|polo\b|candy|chewy|sekerleme|draje\b|karamela|haribo|mentos|tic tac|halls\b|marshmallow|jelly|"
                r"kopuk seker|pamuk seker|seker\b|sekeri\b|sekerler|yumusak seker|sert seker|assortment|lokumlu seker",
                "", r"sekersiz|hastalig|pancar", "", "wrapped candy"),

    # --- Bakery, cereals ---
    ("0111398", r"baklava|kadayif|sobiyet|burma kadayif|sutlu nuriye|kunefe|sekerpare|tulumba|revani|irmik tatlisi|"
                r"sam tatlisi|kalburabasti|lokma tatlisi", "", r"yufkasi|yufka\b|tozu|karisim", "", "baklava and syrup desserts"),
    ("0111399", r"simit|pogaca|acma\b|acmasi|kumru|izmir gevregi|tahinli corek|kandil simidi", "", r"aromali|cips|misir|bugday|yulaf|tahil|kakaolu", "",
                "simit, pogaca"),
    ("0111401", r"misir gevregi|bugday gevregi|tahil gevregi|corn flakes|cornflakes|granola|musli|muesli|yulaf ezmesi|yulaf\b|"
                r"kahvalti gevregi|tahilli gevrek|gevrek\b|gevrek\b.*(tahil|ring|halka|kakaolu|balli)|fitness\b|chocapic|cini minis|coco pops|cocopops|gevregi\b|bran flakes|special k|kinoa|chia tohumu",
                "", r"yulaf sutu|yulaf ici|yulafli (biskuvi|kurabiye|kek)|yogurt|activia|kefir|icecek|barista", "", "breakfast cereal"),
    ("0111392", r"kek\b|kekler|keki\b|kekleri|pasta\b|pastasi|pastalar|rulo pasta|ekler|kruvasan|croissant|muffin|brownie|donut|"
                r"tart\b|turta|turtasi|pandispanya|corek|coregi|waffle|pankek|pancake|cheesecake|eclair|madlen|dankek|sufle|"
                r"islak kek|biscolata|o pops|pasta tabani|tart tabani|yufka\b|yufkasi|pastel de nata|ciambella|panettone|"
                r"churros|lokma\b|savarin|cupcake|biskuvili pasta|browni|paykek|haylayf|hosbes|topkek|kuruvasan|"
                r"popkek|kekstra",
                "", r"tozu|toz\b|karisim|kalibi|kabi|bicagi|kremasi|ucgen yufka", "", "other bakery products"),
    ("0111311", r"ekmek\b|ekmegi|ekmekler|lavas|tortilla|pide\b|pidesi|bazlama|tost ekmegi|sandvic ekmegi|hamburger ekmegi|"
                r"baget\b|bagel|cavdar|kepekli ekmek|tam bugday ekmek|ramazan pide|somun\b|francala|durum ekmegi|bulgur ekmegi|"
                r"ciabatta|focaccia|glutensiz ekmek", "", r"kizartma makin|bicagi|kutusu|kirintisi|ici\b|sepeti|kalibi", "",
                "bread"),

    # --- Chocolate (after wafers, biscuits, spreads, milk drinks, ice cream) ---
    ("0118512", r"cikolata|cikolatasi|cikolatali|bitter\b|pralin|truf\b|kinder|milka|toblerone|snickers|twix|mars\b|bounty|"
                r"albeni|metro\b|ulker cokonat|kakao\b|kakaosu|ferrero|rocher|lindt|nestle damak|damak (antep|fistikli|sutlu|bitter|ala)|"
                r"gofrette|m m s|m&m|cokoprens|caramio|cokokat|lion\b|sutlu cik|tablet cik|cikolata kaplamali|"
                r"draje cikolata|kakaolu kaplama|nestle crunch|godiva|raffaello|bar\b",
                "", r"kabi|kalibi", "", "chocolate"),

    # --- Grains, pasta, legumes ---
    ("0111502", r"sehriye|tel sehriye|arpa sehriye|yildiz sehriye|harf sehriye|kus dili", "", r"pilav|bulgur|corba", "", "vermicelli and soup pasta"),
    ("0111501", r"makarna|makarnasi|spagetti|spaghetti|penne|fusilli|burgu\b|fiyonk|kelebek makarna|lazanya|eriste|eristesi|"
                r"kuskus|tagliatelle|linguine|rigatoni|kuru manti|farfalle|orzo|tortellini|ravioli|fettuccine|boncuk makarna|"
                r"kalem makarna|midye makarna|deve boynu|yuksuk makarna|tam bugday makarna|manti makarna",
                "", r"sosu|tencere|suzgec|kasigi|makinesi|salatasi|peynir", "", "pasta"),
    ("0111121", r"pirinc\b|pirinci\b|baldo|osmancik|jasmine|basmati|kirik pirinc|risotto|pilavlik pirinc", "",
                r"unu\b|patlag|cips|sut\b|kek|gofret|krem|kraker|eriste|pilav\b|pilavi\b", "", "rice"),
    ("0111192", r"bulgur|bulguru", "", r"ekmegi|kofte", "", "bulgur"),
    ("0111211", r"un\b|bugday unu|ekmeklik un|baklavalik un|tam bugday unu|misir unu|pirinc unu|nohut unu|cavdar unu|irmik\b|irmigi|"
                r"nisasta|nisastasi|galeta unu|kepek\b|yulaf unu|badem unu|karabugday", "", r"kurabiye|kek\b|tatli|corek|helva|biskuvi|galeta\b(?! unu)", "",
                "flour and semolina"),
    ("0117611", r"kuru fasulye|fasulye\b|fasulyesi|barbunya|borulce|kuru bakla|bakla\b|mas fasulye", "", r"taze|konserve|haslanmis|yemegi|pilaki|"
                r"salata|ayse kadin|sirik|dondurulmus|zeytinyagli", "", "dried beans"),
    ("0117632", r"nohut", "", r"leblebi|konserve|haslanmis|unu|cips|humus", "", "chickpeas"),
    ("0117643", r"mercimek", "", r"kofte|corba|cips|kraker|makarna|unu", "", "lentils"),

    # --- Dairy (before spices: "karabiberli gouda" is cheese) ---
    ("0114331", r"krema\b|kremasi|kaymak\b|kaymagi\b|sut kremasi|eksi krema|crema\b|cooking cream|sefkrema|sef krema", "", r"pasta kremasi|"
                r"santi|tozu|kahve kremasi|cikolata kremasi|findik kremasi|kremali", "", "cream and clotted cream"),
    ("0114503", r"tulum", "", "", "", "tulum cheese"),
    ("0114504", r"krem peynir|labne|surulebilir peynir|ucgen peynir|peynir ucgen|ucgen\b|kare peynir|philadelphia|peynir kremasi|"
                r"light krem peynir|keci krem|quark|sur ?mix|surme\b|surmelik", "", "", "", "spreadable cheese"),
    ("0114502", r"kasar|kashar|cheddar|gouda|edam\b|tost peyniri|dilimli peynir|gravyer|parmesan|parmigiano|emmental|"
                r"rendelenmis peynir|pizza peyniri|eski kasar|taze kasar|maasdam|grana padano", "", r"cips|kraker|pogaca|borek|pizza\b|"
                r"tost\b|simit|pide|sos\b|krakeri|cheddarli krem", "", "kashar and yellow cheese"),
    ("0114505", r"mozzarella|mozarella|burrata|rokfor|roquefort|brie\b|camembert|hellim|halloumi|dil peyniri|orgu peyniri|cecil|"
                r"lor\b|lor peyniri|cokelek|ezine|mihalic|otlu peynir|civil|abaza|kars gravyer|deri peynir|kelle peyniri|"
                r"cerkez peyniri|mascarpone|ricotta|burgu peynir|keci peyniri|koyun peyniri|manda peyniri|tel peyniri|golot|carra|sepet peyniri|"
                r"kasar\b.*(kars)", "", r"cips|kraker|pogaca|borek|pizza\b|tost\b|simit|pide", "", "local cheeses"),
    ("0114501", r"beyaz peynir|feta\b|inek peyniri|tam yagli peynir|yarim yagli peynir|peynir\b|peyniri\b|klasik peynir|"
                r"salamura peynir|tava peyniri", "", r"cips|kraker|pogaca|borek|pizza\b|tost\b|simit|pide|cubuk|aromali|"
                r"rendesi|sos\b|krakeri|biskuvi|peynirli", "", "white cheese"),
    ("0114601", r"yogurt|yogurdu|yogurtlar|suzme yogurt|kaymakli yogurt|probiyotik yogurt|meyveli yogurt|"
                r"protein yogurt|skyr|grek yogurt|buyume kupu", "", r"cips|kraker|aromali cerez|kurusu|tozu", "", "yoghurt"),
    ("0114605", r"ayran|kefir|yayik", "", "", "", "ayran"),
    ("0114201", r"^(?=.*\bsut(u)?\b)(?=.*\b(yarim yagli|light|yagsiz|1 5)\b)|badem sutu|yulaf sutu|soya sutu|"
                r"hindistan cevizi sutu|bitkisel sut|findik sutu|pirinc sutu|bitkisel icecek|bitkisel bazli|yulafli icecek|alpro|oatly|barista", "", r"tozu|cikolata|kahve\b", "",
                "semi-skimmed milk and milk alternatives"),
    ("0114111", r"sut\b|sutu\b|tam yagli sut|uht sut|gunluk sut|pastorize|organik sut|keci sutu|inek sutu|cig sut",
                "", r"tozu|sutlu|cikolata|recel|kremasi|kaymak|bebek|devam|kahve|helva|corek|kek|biskuvi|cay\b", "", "whole milk"),
    ("0115211", r"tereyag|tereyagi|tere yag|sade yag|butter\b", "", r"kurabiye|biskuvi|kraker|aromali|kek\b|cips|pogaca|kruvasan", "", "butter"),
    ("0115301", r"margarin|kahvaltilik yag|bitkisel yag.*(paket|kase|250)|kase margarin|paket margarin|becel|sana\b|rama\b|"
                r"kremali bitkisel|tava margarin|bizim yag|teremyag|terem yag", "", "", "", "margarine"),

    # --- Spices, herbs, salt ---
    ("0119402", r"karabiber\b|karabiberi\b|pul biber\b|pul biberi\b|isot\b|kimyon\b|kekik\b|kuru nane|nane\b.*(kuru|toz|ogutulmus)|"
                r"tarcin\b|zencefil\b|kori\b|zerdecal\b|sumak\b|baharat\b|baharati\b|baharatlari\b|toz biber\b|"
                r"kirmizi biber (toz|ogutulmus)|yenibahar|karanfil\b|kari\b|muskat|biberiye\b|defne|cesni\b|cesnisi\b|kofte harci|"
                r"tavuk harci|limon tuzu|susam\b|corek otu\b|keten tohumu|chia\b|hashas\b|safran\b|vanilya\b|kakule|anason\b|mahlep|"
                r"meyan\b|paprika|sarimsak tozu|sogan tozu|toz sarimsak|toz sogan|kirmizi pul|cesnile|harc\b|harci\b", "", r"cips|kraker|simit|cubuk|ekmek|sakiz|cay\b|cayi|kolonya", "", "spices"),
    ("0119401", r"maydanoz|maydonoz|dereotu|nane\b|roka\b|tere\b|feslegen|reyhan|semizotu|taze sogan|taze sarimsak|kekik taze|yesillik|"
                r"ebegumeci|ispit|labada|madimak|kuzukulagi|tere otu", "", r"kuru|toz|ogutulmus|cay|sakiz|seker|aromali|"
                r"limonata|sos|ezme|\d+ ?(g|gr)\b", "", "fresh herbs"),
    ("0119311", r"tuz\b|tuzu\b|kaya tuzu|deniz tuzu|iyotlu|sofra tuzu|himalaya tuzu", "", r"limon tuzu|tuzlu|tuzluk|banyo|patlagi", "", "salt"),

    # --- Meat ---
    ("0112311", r"sucuk|sucugu", "", r"cips|aromali|cesnili|pizza|tost|borek|pogaca|pide|kraker|cevizli|pestil", "", "sucuk"),
    ("0112392", r"(pilic|tavuk|hindi)\b.*\b(salam|salami|jambon|fume|pastirma|kavurma)|(salam|salami|jambon|fume)\b.*\b(pilic|tavuk|hindi)",
                "", r"pizza|tost|sandvic", "", "poultry salami"),
    ("0112312", r"salam|salami|jambon|pastirma|fume et|dana fume|bresaola|kangal salam", "", r"pizza|tost|sandvic|cips|aromali", "", "beef salami"),
    ("0112511", r"sosis|sosisi|frankfurter|hot dog|hotdog|kokteyl sosis|wiener", "", r"ekmegi|sos\b|sosu", "", "sausage"),
    ("0112401", r"ciger|cigeri|bobrek|iskembe|iskembesi|yurek|beyin|paca|taslik|kelle\b|uykuluk|mumbar|dalak|bumbar|sirdan",
                "", r"cigerli|arnavut|kofte|corba|cips|yagi", "", "offal"),
    ("0112246", r"pilic\b|pilici|tavuk\b|tavugu|hindi\b|hindisi|kanat\b|but\b|baget but|gogus fileto|tavuk gogus|tavuk incik|"
                r"tavuk pirzola|tavuk bonfile|tavuk kalcali|kanat uclari|tavuk sis|bildircin|ordek|kaz\b",
                "", r"suyu|bulyon|aromali|cesnili|cips|corba|mama|sos\b|sosu|baharat|kraker|bulgur|kofte|doner|nugget|snitzel|"
                r"salam|sucuk|sosis|jambon|harci|cubuk\b", "", "chicken and poultry meat"),
    ("0112230", r"kuzu|koyun\b|keci eti|oglak", "", r"peynir|sut|yogurt|tulum|kokorec|ciger|kavurma|kofte|doner|kulagi", "", "lamb meat"),
    ("0112214", r"dana\b|danadan|kiyma|kiymasi|kusbasi|antrikot|bonfile|biftek|kontrfile|nuar|tranc|sigir|kemikli et|kaburga|"
                r"dana incik|kasap\b|et\b|kirmizi et|rosto|madalyon|kontr file|asado|t bone|ribeye|tomahawk|kol eti|"
                r"gerdan|sokum|dana eti|sigir eti", "", r"suyu|bulyon|aromali|cips|sos\b|sosu|kemik suyu|jambon|salam|pastirma|"
                r"kofte|doner|kavurma|sosis|sucuk|mama|hindistan|tavuk|pilic|balik|cikolata|kuzu|keci", "", "beef and veal"),

    # --- Fish (canned fish is above) ---
    ("0113121", r"somon", "", r"yagi|kapsul|omega", "", "salmon"),
    ("0113151", r"palamut|torik", "", "", "", "bonito"),
    ("0113191", r"levrek|cipura|hamsi|istavrit|mezgit|uskumru|sardalya|lufer|kalkan|alabalik|barbun\b|karides|kalamar|midye\b|ahtapot|"
                r"balik\b|baligi|baliklar|surimi|yengec|kefal|lagos|orfoz|dil baligi|mercan|sinarit|cupra|tirsi|zargana|kolyoz|"
                r"sazan|yayin baligi|pangasius|morina|hake", "", r"yagi|kapsul|omega|yemi|akvaryum|baharati|makarna", "", "other fish and seafood"),

    # --- Oils ---
    ("0115131", r"zeytinyagi|zeytin yagi|sizma|riviera|pomace", "", r"zeytinyagli|sabun|krem|cips|ton\b|sardalya|kurabiye", "",
                "olive oil"),
    ("0115112", r"aycicek yagi|aycicegi yagi|aycicek\b.*\byag|misir ozu|misirozu|misir yagi|kanola|findik yagi|bitkisel yag|"
                r"kizartma yagi|yemeklik yag|soya yagi|palm yagi|susam yagi|hindistan cevizi yagi|sivi yag|bitkisel karisim|aycicek\b",
                "", r"sabun|krem|ton\b|sardalya|cips|cekirdegi", "", "sunflower and other vegetable oils"),

    # --- Eggs ---
    ("0114811", r"yumurta\b|yumurtasi|yumurtalar|organik yumurta|koy yumurtasi|gezen tavuk yumurta", "", r"eriste|makarna|sehriye|"
                r"cikolata|kinder|surpriz|kabi|kalibi|yumurtalik|et\b|haslama", "", "eggs"),

    # --- Nuts and dried fruit ---
    ("0116711", r"kuru uzum|uzum kurusu|sultani|kus uzumu|kuru incir|incir kurusu|kuru erik|erik kurusu|dut kurusu|kuru dut|"
                r"kuru meyve|meyve kurusu|kurutulmus meyve|elma kurusu|armut kurusu|ananas kurusu|mango kurusu|cilek kurusu|"
                r"kizilcik kurusu|yaban mersini kurusu|goji|kuru visne|meyve topu|meyve cipsi", "", "", "", "raisins and dried fruit"),
    ("0116791", r"hurma\b|hurmasi|medjool", "", r"trabzon|cennet", "", "dried dates"),
    ("0116793", r"kuru kayisi|kayisi kurusu|gun kurusu|gun kurutulmus kayisi|jumbo kayisi", "", "", "", "dried apricots"),
    ("0116854", r"antep fistigi|antep fistik|boz ic|pistachio|siirt fistigi", "", r"baklava|kadayif|cikolata|"
                r"dondurma|lokum|helva|ezmesi|kremasi", "", "pistachios"),
    ("0116886", r"yer fistigi|yerfistigi|fistik\b|cerez\b|karisik cerez|karisik kuruyemis|kuruyemis|kokteyl cerez|"
                r"fistik ici|tuzlu fistik|cerezya|mini mix|lux mix|kuruyemis", "", r"ezmesi|kremasi|yagi|cam fistigi", "", "peanuts and mixed nuts"),
    ("0116811", r"badem\b|badem ici|bademi|kaju|macadamia|pekan|brezilya cevizi|cam fistigi|hindistan cevizi\b", "", r"sutu|ezmesi|unu|yagi|sekeri|kurabiye|"
                r"cikolata|gofret|krem|ozu|cevizli|dondurma", "", "almonds and other tree nuts"),
    ("0116843", r"findik\b|findik ici|findigi|kavrulmus findik|ic findik", "", r"kremasi|ezmesi|yagi|sutu|cikolata|gofret|"
                r"biskuvi|kurabiye|kek|krem|unu", "", "hazelnuts"),
    ("0116862", r"ceviz\b|ceviz ici|cevizi\b", "", r"hindistan|brezilya|baklava|kurabiye|kek|cikolata|sucuk|lokum|helva", "", "walnuts"),
    ("0116891", r"kabak cekirdegi|kabak cekirdek", "", "", "", "pumpkin seeds"),
    ("0116897", r"leblebi", "", r"tozu|unu|sekeri", "", "roasted chickpeas"),
    ("0116898", r"ay cekirdegi|aycekirdegi|cekirdek\b|cekirdegi\b|tuzlu cekirdek", "", r"kabak|yagi|ekmegi|uzum|kayisi|cekirdeksiz", "",
                "sunflower seeds"),

    # --- Fresh fruit (after juices, jams, dried fruit and flavoured products) ---
    ("0116121", r"muz\b|muzu\b|muzlar|ananas\b|mango\b|avokado|papaya|ejder meyvesi|passion|pitaya",
                "", r"\d+ ?(ml|lt|l|cl)\b|aromali|cips|kurusu|suyu|nektar|pure|dondurma|sut|kek|puding|kraker|gofret", "", "bananas and tropical fruit"),
    ("0116221", r"limon\b|limonu\b|misket limonu|lime\b", "", r"\d+ ?(ml|lt|l|cl)\b|suyu|sosu|tuzu|aromali|kolonya|limonata|kabugu|cayi|kurabiye|kek|"
                r"sekeri|sekerleme|lokum|maden|soda", "", "lemon"),
    ("0116231", r"portakal\b|portakali\b|greyfurt|kan portakali|yafa\b|washington", "", r"\d+ ?(ml|lt|l|cl)\b|suyu|nektar|aromali|recel|marmelat|kabugu|"
                r"kek|cikolata|lokum|cayi|gazoz", "", "orange and grapefruit"),
    ("0116241", r"mandalina|klementin|satsuma", "", r"\d+ ?(ml|lt|l|cl)\b|suyu|aromali|recel|cikolata|lokum|gazoz", "", "mandarin"),
    ("0116311", r"elma\b|elmasi\b|granny smith|starking|golden elma|fuji\b|gala\b|amasya elma|misket elma", "", r"\d+ ?(ml|lt|l|cl)\b|suyu|sirke|aromali|cips|kurusu|"
                r"pure|recel|turta|kek|cayi|lokum|gazoz|soda|dilim patates", "", "apple"),
    ("0116321", r"armut\b|armudu\b|ayva\b|ayvasi\b|deveci armut|santa maria", "", r"\d+ ?(ml|lt|l|cl)\b|suyu|aromali|recel|kurusu|tatlisi", "", "pears and quinces"),
    ("0116351", r"seftali\b|nektarin|erik\b|erigi\b|kiraz\b|visne\b|kayisi\b|zerdali|can erigi|murdum|incir\b|inciri\b|trabzon hurmasi|"
                r"cennet hurmasi|kestane\b|yenidunya|musmula", "", r"\d+ ?(ml|lt|l|cl)\b|suyu|nektar|aromali|recel|marmelat|kurusu|pestil|kompost|likor|lokum|"
                r"cayi|sekeri|pekmez|kebap|kuru\b", "", "peach, stone and other fruit"),
    ("0116451", r"cilek\b|cilegi\b|ahududu\b|bogurtlen\b|yaban mersini\b|frambuaz\b|dut\b|orman meyve", "", r"\d+ ?(ml|lt|l|cl)\b|suyu|aromali|recel|kurusu|dondurma|sut|"
                r"yogurt|puding|kek|gofret|cikolata|lokum|cayi|pestil|pekmez", "", "strawberries and berries"),
    ("0116511", r"uzum\b|uzumu\b|cekirdeksiz uzum|siyah uzum|razaki", "", r"\d+ ?(ml|lt|l|cl)\b|suyu|kurusu|kuru\b|pekmez|sirke|aromali|cekirdegi", "",
                "grapes"),
    ("0116521", r"kivi\b|kivisi\b", "", r"\d+ ?(ml|lt|l|cl)\b|suyu|aromali", "", "kiwi"),
    ("0116531", r"kavun\b|kavunu\b", "", r"\d+ ?(ml|lt|l|cl)\b|aromali|cekirdegi|cilek", "", "melon"),
    ("0116541", r"karpuz\b|karpuzu\b", "", r"\d+ ?(ml|lt|l|cl)\b|aromali|cekirdegi|sakiz|cilek|gazli|icecek", "", "watermelon"),
    ("0116591", r"nar\b|nari\b|nar tanesi", "", r"\d+ ?(ml|lt|l|cl)\b|suyu|eksi|aromali|cayi", "", "pomegranate"),

    # --- Fresh vegetables ---
    ("0117123", r"lahana|lahanasi|bruksel", "", r"\d+ ?(ml|lt|l|cl)\b|tursu|sarma|dolma", "", "cabbage"),
    ("0117131", r"karnabahar|brokoli", "", "", "", "cauliflower and broccoli"),
    ("0117141", r"marul|kivircik\b|aysberg|iceberg|gobek salata|lolo\b|akdeniz yesillik|salata yesillik|yesil salata|bebek yaprak", "",
                r"sosu|tohum", "", "lettuce"),
    ("0117151", r"ispanak|ispanagi|pazi\b", "", r"\d+ ?(ml|lt|l|cl)\b|borek|pogaca|cips|kek", "", "spinach"),
    ("0117211", r"carliston|sivri biber|yesil biber|kil biber|dolmalik biber|dolma biber|aci biber\b", "", r"\d+ ?(ml|lt|l|cl)\b|tursu|salca|"
                r"kozlenmis|toz|pul|sos|ezme|dolmasi", "", "long green pepper"),
    ("0117215", r"kapya|biber\b|biberi\b|kirmizi biber|sari biber|renkli biber|kaliforniya biber", "", r"\d+ ?(ml|lt|l|cl)\b|tursu|salca|"
                r"kozlenmis|toz|pul|sos|ezme|karabiber|isot|baharat|dolmasi|cips|kurusu|kuru\b|recel", "", "other peppers"),
    ("0117222", r"salatalik|hiyar\b", "", r"\d+ ?(ml|lt|l|cl)\b|tursu|kolonya|aromali", "", "cucumber"),
    ("0117234", r"patlican|patlicani", "", r"\d+ ?(ml|lt|l|cl)\b|tursu|kozlenmis|salata|ezme|imam|kebap|cips|recel", "", "eggplant"),
    ("0117241", r"domates\b|domatesi\b|cherry domates|salkim domates|kokteyl domates|pembe domates", "", r"\d+ ?(ml|lt|l|cl)\b|salca|sos\b|sosu|puresi|rende|"
                r"suyu|kurusu|kurutulmus|ketcap|cips|aromali|ezme|biber salcasi|peynirli|domatesli", "", "tomatoes"),
    ("0117253", r"kabak\b|kabagi\b|sakiz kabagi|bal kabagi|balkabagi", "", r"\d+ ?(ml|lt|l|cl)\b|cekirdegi|cekirdek|tatlisi|tatli\b|pogaca|recel|cips|dolmasi|"
                r"mucver", "", "courgette and squash"),
    ("0117312", r"taze fasulye|ayse kadin|sirik fasulye|barbunya taze|bezelye\b|bamya\b|bakla taze|borulce taze|taze bakla|taze bezelye|"
                r"misir kocan|taze misir|enginar", "", r"\d+ ?(ml|lt|l|cl)\b|kuru\b|zeytinyagli|yemegi", "",
                "green beans and other pod vegetables"),
    ("0117410", r"havuc\b|havucu\b|kereviz|pancar\b|salgam\b|yer elmasi", "", r"\d+ ?(ml|lt|l|cl)\b|suyu|salgam suyu|tursu|cips|kek|recel|salata", "",
                "carrots and root vegetables"),
    ("0117416", r"turp\b|turpu\b|kirmizi turp|siyah turp|bayir turpu", "", r"\d+ ?(ml|lt|l|cl)\b|tursu", "", "radish"),
    ("0117421", r"sarimsak\b|sarimsagi\b", "", r"\d+ ?(ml|lt|l|cl)\b|toz|tozu|sos|sosu|aromali|cips|kraker|tursu|ezme|ogutulmus|granul|yogurt", "", "garlic"),
    ("0117431", r"sogan\b|sogani\b|kuru sogan|kirmizi sogan|arpacik|mor sogan", "", r"\d+ ?(ml|lt|l|cl)\b|toz|tozu|halka|cips|aromali|tursu|kraker|ogutulmus|"
                r"granul|corek|taze sogan", "", "onions"),
    ("0117445", r"pirasa", "", r"\d+ ?(ml|lt|l|cl)\b|yemegi", "", "leek"),
    ("0117452", r"mantar\b|mantari\b|istiridye mantari|kultur mantari|shiitake|portobello", "", r"\d+ ?(ml|lt|l|cl)\b|sos|corba|pizza|tursu|kurusu", "", "mushrooms"),
    ("0117511", r"patates\b|patatesi\b|tatli patates|taze patates|yemeklik patates|kizartmalik patates", "", r"\d+ ?(ml|lt|l|cl)\b|cips|cipsi|kizartmasi|"
                r"pure|puresi|parmak|elma dilim|baharat|salata|aromali|kraker|pogaca|borek", "", "potatoes"),
]

# Non-food shelves of a supermarket that group 05's rules miss or misread.
MARKET = [
    ("0561101", r"ariel\b|omo\b|persil|tursil|alo\b|bingo\b.*(matik|sivi|jel|toz|beyaz|renkli)|abc\b.*(matik|sivi|toz)|yumos|vernel|"
                r"softlan|camasir|detarjan|matik\b|cam det|leke cikarici|vanish", "", r"makinesi temizleyici|amonyak|sivi krem", "", "laundry products"),
    ("0561102", r"finish\b|fairy\b|pril\b|bulasik|renax|parlatici|powerball|tablet\b.*(bulasik|makine)|makine kapsul", "", "", "",
                "dishwashing products"),
    ("0561103", r"yuzey|banyo spreyi|wc\b|klozet|camasir suyu|cif\b|domestos|asperox|bref\b|harpic|temizleyici|"
                r"genel amacli|kirec|lavabo acici|cam temizle|yag sokucu|makinesi temizleyici", "", "", "", "cleaning products"),
    ("1312001", r"gillette|mach 3|tiras bicag|jilet|yedek bicak", "", r"jel|kopu|krem|balsam|losyon|deodorant", "", "razor blades"),
    ("1312016", r"dis macun|d macunu|dis jeli", "", "", "", "toothpaste"),
    ("1312030", r"hijyenik ped|ped\b|pedi\b|molped|orkid|kotex|always\b|tampon|gunluk ped|pantiliner", "", r"gogus|emzirme", "", "sanitary pads"),
    ("1329129", r"bebek bezi|bebek bez|cocuk bezi|kulot bez|sleepy\b|prima\b.*(beden|numara|bebek)|molfix|bebem\b|pampers|huggies|"
                r"(yeni dogan|newborn|midi|maxi|junior|mini)\b.*\b(\d+ ?li|\d+ ?lu|\d+ adet)", "", "", "", "baby diapers"),
    ("1312022", r"prezervatif|kondom|emici kulot|hasta bezi|yetiskin bez|tuy dokucu|agda|biberon\b(?! \d)|emzik|bebek bakim|pisik|"
                r"kulak cubu|pamuk|banyo lifi|tiras jeli|tiras kopu|kopuk normal|derby kopuk|ates olcer|bebek yag|"
                r"agiz bakim|agiz calkalama|listerine|dis ipi|lens solusyon", "", "", "", "other personal care products"),
    ("1312025", r"sac kremi|sac bakim|sac boya|renk acici|sac spreyi|sac jole|jole\b|fon suyu|sac maskesi|sac serumu|sac kopugu|sampuan|"
                r"palette\b|koleston|garnier.*(sac|boya)|briyantin|wax\b", "", "", "", "hair care products"),
    ("1312020", r"deodorant|deo\b|roll on|stick\b.*(erkek|kadin)|antiperspirant", "", "", "", "deodorant"),
    ("1312023", r"krem\b|kremi\b|serum\b|serumu\b|nemlendirici|losyon|vucut|yuz yikama|temizleme jeli|temizleme kopugu|tonik\b|maske\b|"
                r"makyaj|ruj\b|oje\b|maskara|fondoten|allik|far\b|eyeliner|kapatici|pudra\b|dudak|vaselin|vaseline|micellar|"
                r"misel|gunes kremi|bb krem|cc krem|siyah nokta|peeling|goz kalemi|lip gloss|kirpik|"
                r"gul suyu|bakim yagi|bakim bandi|stick yag|kalem\b.*(goz|dudak|kas)|golden rose|flormar|maybelline|"
                r"loreal|l oreal|nivea|garnier|neutrogena", "", r"peynir|santi|karamel|tatli", "", "cosmetics"),
    ("0561915", r"hasere|haşere|sinek|bocek|raid\b|elektro mat|mat tablet|sivrisinek|hamamboceği|hamambocegi|fare zehiri|"
                r"lavanta kesesi|guve|nem alici|ayakkabi boyasi|cilasi", "", "", "", "insecticides and other household goods"),
    ("0561198", r"yuzey temizleme havlu|temizleme havlusu|islak yuzey", "", "", "", "surface cleaning wipes"),
    ("0561903", r"kagit havlu|havlu\b.*\b\d+ ?(li|lu)\b|pecete", "", r"pamuk|banyo|el havlusu|yuz havlusu", "", "paper towels and napkins"),
]
