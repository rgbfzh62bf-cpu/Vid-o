import re

NUM = {"2": "deux", "3": "trois", "4": "quatre", "5": "cinq", "6": "six", "7": "sept", "8": "huit", "9": "neuf",
       "10": "dix", "12": "douze", "15": "quinze", "17": "dix sept", "22": "vingt deux", "25": "vingt cinq",
       "30": "trente", "31": "trente et un", "1": "un", "0": "zéro", "11": "onze", "13": "treize", "14": "quatorze",
       "16": "seize", "18": "dix huit", "20": "vingt", "21": "vingt et un", "24": "vingt quatre"}


def norm_tokens(w):
    w = w.lower().replace("’", "'")
    w = w.replace("%", " pour cent ").replace(",", " virgule ") if re.search(r"\d", w) else w
    w = re.sub(r"(\d+)", lambda m: " " + NUM.get(m.group(1), m.group(1)) + " ", w)
    w = re.sub(r"[^\w' -]", " ", w).replace("-", " ").replace("'", " ")
    return [t for t in w.split() if t]


