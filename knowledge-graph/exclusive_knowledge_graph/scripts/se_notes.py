"""Hand-reviewed inputs for the Super Exclusive knowledge base (reviewed 1 Dec 2026)."""

# slug: (categories, tags, what they do)
PROFILE = {
 "sourav-joshi": (["Lifestyle", "Travel", "Art & Design", "Family entertainment"], ["daily vlogs", "family", "travel", "cars", "sketch art"],
                  "Daily family and travel vlogger who also runs a drawing channel."),
 "techno-gamerz": (["Gaming", "Entertainment", "Technology & AI"], ["GTA storylines", "mobile gaming", "gaming skits", "phone and PC tech"],
                   "Gaming creator behind Techno Gamerz, with a personal account and a channel-brand account."),
 "mythpat": (["Comedy", "Gaming", "Entertainment"], ["meme commentary", "gaming videos", "reaction comedy", "tech"],
             "Comedy and gaming creator with a main channel and a gaming channel."),
 "gamerfleet": (["Gaming", "Lifestyle", "Automotive"], ["Minecraft", "livestreams", "gaming vlogs", "cars"],
                "Gaming creator with Minecraft, general gaming and shorts channels, plus lifestyle reels."),
 "slayy-point": (["Comedy", "Entertainment", "Travel", "Gaming"], ["commentary comedy", "challenges", "desi trends", "travel vlogs"],
                 "Comedy duo (Gautami Kawale and Abhyudaya Mohan) with main, gaming/variety and shorts channels."),
 "gautami-kawale": (["Lifestyle", "Comedy", "Beauty", "Travel"], ["storytelling", "hair care", "skincare", "travel diaries"],
                    "Co-creator of Slayy Point with a personal lifestyle account."),
 "abhyudaya-mohan": (["Comedy", "Lifestyle", "Travel"], ["short comedy", "travel vlogs", "football"], "Co-creator of Slayy Point with a personal account."),
 "sahil-joshi": (["Lifestyle", "Travel", "Fitness", "Automotive"], ["family vlogs", "travel", "gym", "SUV and road trips"],
                 "Family, travel and challenge vlogger."),
 "piyush-joshi": (["Gaming", "Technology & AI"], ["battle-royale livestreams", "gaming gear", "phones"], "Gaming creator and livestreamer."),
 "avantika-bhatt": (["Lifestyle", "Fashion", "Beauty"], ["get ready with me", "festive fashion", "couple moments", "travel"],
                    "Fashion, lifestyle and beauty creator."),
 "urmila-lawekar": (["Lifestyle", "Food", "Travel"], ["mini vlogs", "food tasting", "fitness and travel", "festive"], "Lifestyle, food and travel vlogger."),
 "mahi-deswal": (["Beauty"], ["skincare reviews", "makeup demos", "product round-ups"], "Skincare and makeup reviewer."),
 "suhana-grover": (["Beauty", "Fashion", "Lifestyle"], ["ethnic wear", "personal care", "makeup tutorials"], "Fashion, beauty and personal-care creator."),
 "tage-tunia": (["Fashion", "Beauty"], ["affordable hauls", "try-ons", "retail finds"], "Affordable fashion try-on and haul creator."),
}
TEAM_NOTE = {"mahi-deswal": ("Glam", "152"), "suhana-grover": ("Glam", "115"), "tage-tunia": ("CAP", "094")}  # existing Exclusive roster rows

# (city or region, confidence, basis, source)
PLACE = {
 "avantika-bhatt": ("Haldwani | Delhi", "Verified", "written in the creator's Instagram bio", "https://www.instagram.com/avantikabhhatt/"),
 "suhana-grover": ("Delhi, Jaipur, Mumbai", "Verified", "written in the creator's Instagram bio", "https://www.instagram.com/beautifulicious_ori/"),
 "gamerfleet": ("Haldwani (origin)", "Verified", "creator's own caption: from Haldwani to the Pokemon World Championships",
                "https://www.instagram.com/p/Dd6YnFypfDK/"),
 "sourav-joshi": ("Haldwani", "Likely", "news report", "https://www.news18.com/amp/india/who-is-youtuber-sourav-joshi-latest-target-of-the-lawrence-bishnoi-gang-9124678.html"),
 "tage-tunia": ("Itanagar", "Likely", "Opraah roster", "roster"),
 "mahi-deswal": ("New Delhi", "Likely", "Opraah roster", "roster"),
}

# slug: (date, headline in our words, how checked, url)
NEWS = {
 "sourav-joshi": [
  ("2024 festive season", "Announced brand association with Lava smartphones", "article read", "https://www.indianretailer.com/brandlicense/archives/news/sourav-joshi-joins-lava-international-brand-ambassador-new-campaign.n3094")],
 "mythpat": [
  ("2026-07-02", "Promotional tie-up with Alia Bhatt for the film Alpha, run by Opraah", "article read", "https://www.adgully.com/post/17667/opraah-executes-strategic-promotional-tie-up-between-mythpat-and-alia-bhatt-for-alpha"),
  ("2025-07-20", "Named Lenovo brand ambassador with Jasprit Bumrah ('Damn the Odds' campaign)", "article read", "https://www.marcamoney.com/lenovo-onboards-jasprit-bumrah-and-mythpat-as-brand-ambassadors/")],
 "techno-gamerz": [
  ("2026-02-17", "Reported passing 50 million YouTube subscribers, described as a first for a gaming creator in Asia", "article read", "https://adtechtoday.com/techno-gamerz-hits-50m-subscribers-in-asia/"),
  ("2026-01", "Own post announces role as Good Game India brand ambassador and judge", "creator's own caption", "https://www.instagram.com/p/DTvD5bZkfO5/")],
 "gamerfleet": [("2026-07", "Reported winner of PC Gaming Creator of the Year, India Rising: Road to EWC 2026", "search summary only", "https://www.brandinginasia.com/gamerfleet-wins-pc-gaming-creator-of-the-year-at-india-rising/")],
 "slayy-point": [
  ("2026-04-28", "Interview about years of public scrutiny and cyberbullying", "article read", "https://sigmastory.in/slayy-point-creators-discuss-navigating-cyberbullying-and-fake-hope/"),
  ("older (about 2024)", "Dispute with another creator's fans over a roast video; part of the video was removed", "search summary only", "https://www.latestly.com/social-viral/who-is-gautami-kawale-slayy-point-co-creators-morphed-photos-circulated-online-after-elvish-yadav-fans-attack-her-over-youtube-channels-roast-video-6521990.html")],
 "gautami-kawale": [("2026-10-29", "Magazine feature on growing up with internet culture", "headline read", "https://www.socialketchup.in/sk-magazine/gautami-kawale-on-growing-with-the-internet-12763698")],
}

# Instagram posts reviewed by hand: shortcode -> brand name, or None = no brand identified (counted as C)
IG_BRAND = {}
def _add(brand, codes):
    for c in codes.split():
        IG_BRAND[c] = brand
_add(None, "Df1E9BumY87 Ddx7ZAYmblf DdvYsgeknNi Dds35a4mem4 DdqDTWIqLTA Dcs_MIMq96D DcNei-SKhhF DfyreA4DgbJ DaXoZVRO1zE DZsDnq0oT1e DVLlj0nkaYv "
     "CI2Va0-plsY CHph-ciJoSi DeJ4716t4-e Dd_kXjlOECu Ddy93Q4AYAJ DdwEf5aAkJg Ddn_LKOFq-3 DdfPCjXsKal DgPHdzHN9nx Df7M9NopVIM Df1ynpYpmt6 DfzSWnSCeAV "
     "DfiP4eWBtz0 DfUbtyvJcVE DfUVEZjJ1ya DfOzWLICZMd DfI8GIYJhes DeeTmrBCQxH DeCFRuBpee1 DeW_y37MVuK DePHxw9JOon Dc3nltnNKH0 DgSX9BIDCYe Dd0xGFwO61- "
     "DdQqsH7MfGi Db5zOIVK1er Df4I2J7x59m Ddd5WfUkw9C DYZM9pcEcns DXlxd1KkVG0 DVlYItXEbN1 DUfYP_MkQTW DUC4ykikVtc DUCm6RcEc08 DT940FHkeJS DT9VEEXkQQy "
     "DTuqVZyEUbS DgJyGZXTSPU DgICe7nRXfP DeO8wC4AhJx DdOtrfTBcDu DdJcYS3gxV2 DfP3ulgyz0w Dc5XiTANgIJ")
_add("YouTube", "Dfq7jFvF_i1 DN8Tnjuk5gI"); _add("Samsung", "DeJpaw-ycRT DdtQh7xKf0p DcS76bkKSY4 DcA0NGmKDPK"); _add("realme", "Ddi1X0eqI-w")
_add("Flipkart", "Db3Joa7Kksd"); _add("Red Bull", "DewU-SjiLQd"); _add("Royal Enfield", "Dd1ONFZTXor"); _add("Gap India; Give Into The Cravings", "DaDQqbNKnPV")
_add("Good Game India", "DTvD5bZkfO5"); _add("Netflix", "DEO3o0KyoD4"); _add("Rockstar Games (GTA merchandise)", "De_49sSMGoS")
_add("ChatGPT", "Df191w6pKOQ DfePm7uR2i2 DfXQBdcR5f0"); _add("Pokemon", "Dd6YnFypfDK Dd1Hfwdpt1V"); _add("Alienware; AMD; Reliance Digital", "De8_KY6ymmA")
_add("Redken; Love Beauty and Planet; Dove", "DgIFG_sS9YS"); _add("WHOOP", "DeUZvmnjZez"); _add("Dot & Key", "Dd3QFrEzW7K DeokU2Tv3eI")
_add("Labelshey", "Dfe-xfczl7Q"); _add("Himalaya", "DgXqXehTGFY DdRWu6Hvv_O"); _add("Ai+ smartphone; Flipkart", "DeMWSKgTWB5"); _add("Emergent", "DewdyVSArCp")
_add("The Pink Foundry", "DgXeim0BSBM"); _add("Bioderma", "DgNOYVUPJwe"); _add("celimax; Nykaa", "DgKe0qiPmQO"); _add("House of Makeup", "Df-Bymhub4X")
_add("little_knits1313", "Df20SwoThWY"); _add("Minimalist", "DfPdlCXu7lV"); _add("Flicka", "Dd67Hb6Sxb0"); _add("PAC Cosmetics", "Dd4hrckzt4b")
_add("Yes Madam", "Dd1hymgSJmM Dcl5Lz_hZML"); _add("Portronics", "Dck9WDytXk_"); _add("Care n Class", "Dcb6bz-IR17")
_add("Indulekha", "DfpLcGvyPoc"); _add("everteen", "De970ytyGs-"); _add("Pears", "DejquTWyFsh"); _add("VOX Interior India", "Deb64f6vSYR")
_add("Radhika Boutique", "DeZFgCKyUUY DcgIXM5SaTJ"); _add("V Wash", "DdtxHlvypIr"); _add("Fiorra Lifestyle", "DdUPBDgSJpJ"); _add("AarLa Milano", "DdOHtyOyTjE")
_add("Swiss Beauty", "DdHHzOMycQM"); _add("Evereve", "DclYU7KyPY4"); _add("Flipkart", "Deg7rIZSd7F")

# extra proof tokens seen on review that the rules miss
IG_PROOF = {"Dck9WDytXk_": "discount/promo code (SMART80 in caption)"}

# keyword -> brand, applied to captions, titles and the proof text
BRANDS = [("iQOO", r"iqoo"), ("Buywow", r"buywow"), ("Samsung", r"samsung|galaxy ?(?:s\d|z ?fold|a\d|ai\b)|#withgalaxy"), ("Himalaya", r"himalaya"), ("Odoo", r"odoo"), ("Intel", r"intel(?:core|india|ambassador|gaming|\b)"),
 ("Lenovo", r"lenovo"), ("Amazon", r"amazon(?!minitv)|amzn\."), ("Amazon miniTV", r"amazon ?mini ?tv|playground ?0?2"), ("Flipkart", r"flipkart"), ("Meesho", r"meesho"),
 ("Savana", r"savana"), ("NEWME", r"\bnewme\b"), ("HYPD", r"hypd"), ("ChatGPT", r"chatgpt"), ("Google Gemini", r"gemini|nanobanana"), ("Android", r"android (?:experien|ai)"),
 ("Red Bull", r"red ?bull"), ("Gangstar: Mirage City", r"gangstar|gst\.onelink"), ("Neuro", r"neurogum"), ("OnePlus", r"oneplus|onepl\.us"), ("realme", r"realme"),
 ("HP", r"\bhp\b"), ("EliteHubs", r"elitehubs"), ("Acer", r"\bacer\b"), ("Cosmic Byte", r"cosmic ?byte"), ("Indus Battle Royale", r"indus ?(?:battle|game|royale)"),
 ("Stumble Guys", r"stumble ?guys"), ("Call of Duty", r"call ?of ?duty|\bcodm"), ("World of Tanks / Warships", r"world ?of ?(?:tanks|warships)|wargaming|tanks\.ly"),
 ("MOBA game", r"\bmoba\b"), ("Cookie Run", r"cookie ?run"), ("eFootball", r"efootball|konami"), ("Hero MotoCorp", r"hero ?xtreme"), ("Hyundai", r"hyundai|ioniq"),
 ("Asphalt Legends", r"asphalt|gmlft"), ("Duolingo", r"duolingo"), ("KAYAK", r"kayak"), ("Skyscanner", r"skyscanner"), ("Headout", r"headout"), ("OneCard", r"onecard"),
 ("upGrad", r"upgrad(?!e|ing)"), ("SCALER", r"scaler"), ("Relevel", r"relevel|relvl"), ("Groww", r"groww"), ("CoinSwitch", r"coinswitch"), ("Public app", r"public ?app"),
 ("FamPay / Fyp", r"fyp ?app|fyp ?card|fampay|fypmoney"), ("slice", r"slice ?card|\bslice\b"), ("magicpin", r"magicpin"), ("POPclub", r"popclub"), ("Match Masters", r"match ?masters"),
 ("PlayStation", r"playstation"), ("Airtel", r"airtel"), ("WWE 2K", r"wwe ?2k|sponsoredby2k|2k\.com"), ("Kwality Wall's", r"kwality"), ("Garnier", r"garnier"),
 ("Netflix", r"netflix"), ("Ather", r"\bather\b"), ("Crash Bandicoot: On the Run", r"crash ?(?:bandicoot|on the run)"), ("Free Fire", r"free ?fire"),
 ("BGMI", r"#ad.*bgmi|wow mode"), ("Brawl Stars", r"brawl"), ("Farlight 84", r"farlight"), ("Clash of Titans", r"clash of titans"), ("Genshin Impact", r"genshin"),
 ("Netflix", r"squid ?game"), ("Mamaearth", r"mamaearth"), ("MPL", r"\bmpl\b"), ("simsim", r"simsim"), ("Gritzo", r"gritzo"), ("Swiggy Instamart", r"instamart"),
 ("The Man Company", r"the ?man ?company"), ("Terra", r"terra ?app|terra\.onelink"), ("Lenskart", r"lenskart|lskt"), ("Quizlet", r"quizlet"), ("CuriousJr", r"curious ?jr"),
 ("Audible", r"audible"), ("Cadbury", r"cadbury"), ("Bingo!", r"bingo"), ("Google / YouTube campaign", r"#bollywoodspin|googleindia"), ("Ludo Star", r"ludo ?star"),
 ("JioHotstar / Sports18", r"sports ?18|jiohotstar"), ("Highway Love (Amazon miniTV)", r"highway love"), ("WHOOP", r"whoop"), ("Yes Madam", r"yes ?madam"),
 ("Prime Video", r"primevideo|on prime|prime video")]
