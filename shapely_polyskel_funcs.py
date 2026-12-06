"""مولّد تلقائياً — مكتبة shapely_polyskel لـ APL.

مكتبة shapely_polyskel للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية shapely_polyskel، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SHAPELY_POLYSKEL_FUNCS = {
    "شابيلي_بوليسكيل_بوليسكيل_سكيليتونيز": "shapely_polyskel.polyskel.skeletonize",
    "شابيلي_بوليسكيل_بوليسكيل_سوبتري": "shapely_polyskel.polyskel.Subtree",
    "شابيلي_بوليسكيل_شابيلي_بوليسكيل_ستريغت_سكيليتون": "shapely_polyskel.shapely_polyskel.StraightSkeleton",
    "شابيلي_بوليسكيل_شابيلي_بوليسكيل_ستريغت_سكيليتون_ريدجيس": "shapely_polyskel.shapely_polyskel.StraightSkeleton.ridges",
    "شابيلي_بوليسكيل_شابيلي_بوليسكيل_ستريغت_سكيليتون_ساورك_بوينتس": "shapely_polyskel.shapely_polyskel.StraightSkeleton.source_points",
    "شابيلي_بوليسكيل_شابيلي_بوليسكيل_ستريغت_سكيليتون_سفج": "shapely_polyskel.shapely_polyskel.StraightSkeleton.svg",
    "شابيلي_بوليسكيل_شابيلي_بوليسكيل_ستريغت_سكيليتون_سينكس": "shapely_polyskel.shapely_polyskel.StraightSkeleton.sinks",
}

SHAPELY_POLYSKEL_CONSTS = {
    "شابيلي_بوليسكيل_بوليسكيل_يبسيلون": "shapely_polyskel.polyskel.EPSILON",
}

IMPORT_MODULES = ['shapely_polyskel', 'shapely_polyskel.polyskel', 'shapely_polyskel.shapely_polyskel']
IMPORT_CHECK = r"(?<![\w.])(?:shapely_polyskel)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SHAPELY_POLYSKEL_HELP = [
    "# shapely_polyskel - مكتبة shapely_polyskel للغة APL",
]

_SHAPELY_POLYSKEL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _shapely_polyskel_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SHAPELY_POLYSKEL_CONSTS:
        return SHAPELY_POLYSKEL_CONSTS[word]
    if word in SHAPELY_POLYSKEL_FUNCS:
        return SHAPELY_POLYSKEL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SHAPELY_POLYSKEL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SHAPELY_POLYSKEL_TOKEN.sub(_shapely_polyskel_replace, text)
