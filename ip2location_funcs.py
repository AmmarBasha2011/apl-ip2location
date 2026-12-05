"""مولّد تلقائياً — مكتبة ip2location لـ APL.

مكتبة IP2Location للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية IP2Location، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

IP2LOCATION_FUNCS = {
    "IP_2_لوكاتيون_داتاباس_IP_2_لوكاتيون": "IP2Location.database.IP2Location",
    "IP_2_لوكاتيون_داتاباس_IP_2_لوكاتيون_أغلق": "IP2Location.database.IP2Location.close",
    "IP_2_لوكاتيون_داتاباس_IP_2_لوكاتيون_افتح": "IP2Location.database.IP2Location.open",
    "IP_2_لوكاتيون_داتاباس_IP_2_لوكاتيون_اقرأ_32_كس_2": "IP2Location.database.IP2Location.read32x2",
    "IP_2_لوكاتيون_داتاباس_IP_2_لوكاتيون_اقرأ_رو_128": "IP2Location.database.IP2Location.readRow128",
    "IP_2_لوكاتيون_داتاباس_IP_2_لوكاتيون_اقرأ_رو_32": "IP2Location.database.IP2Location.readRow32",
    "IP_2_لوكاتيون_داتاباس_IP_2_لوكاتيون_جد": "IP2Location.database.IP2Location.find",
    "IP_2_لوكاتيون_داتاباس_IP_2_لوكاتيون_جلب_ادريس_نوع": "IP2Location.database.IP2Location.get_address_type",
    "IP_2_لوكاتيون_داتاباس_IP_2_لوكاتيون_جلب_اري_كود": "IP2Location.database.IP2Location.get_area_code",
    "IP_2_لوكاتيون_داتاباس_IP_2_لوكاتيون_جلب_اس": "IP2Location.database.IP2Location.get_as",
    "IP_2_لوكاتيون_داتاباس_IP_2_لوكاتيون_جلب_اسدومين": "IP2Location.database.IP2Location.get_asdomain",
    "IP_2_لوكاتيون_داتاباس_IP_2_لوكاتيون_جلب_اسن": "IP2Location.database.IP2Location.get_asn",
    "IP_2_لوكاتيون_داتاباس_IP_2_لوكاتيون_جلب_اسوساجيتيب": "IP2Location.database.IP2Location.get_asusagetype",
    "IP_2_لوكاتيون_داتاباس_IP_2_لوكاتيون_جلب_اسيدر": "IP2Location.database.IP2Location.get_ascidr",
    "IP_2_لوكاتيون_داتاباس_IP_2_لوكاتيون_جلب_تيميزون": "IP2Location.database.IP2Location.get_timezone",
    "IP_2_لوكاتيون_داتاباس_IP_2_لوكاتيون_جلب_دومين": "IP2Location.database.IP2Location.get_domain",
    "IP_2_لوكاتيون_داتاباس_IP_2_لوكاتيون_جلب_ديستريكت": "IP2Location.database.IP2Location.get_district",
    "IP_2_لوكاتيون_داتاباس_IP_2_لوكاتيون_جلب_ريجيون": "IP2Location.database.IP2Location.get_region",
    "IP_2_لوكاتيون_داتاباس_IP_2_لوكاتيون_جلب_زيبكود": "IP2Location.database.IP2Location.get_zipcode",
    "IP_2_لوكاتيون_داتاباس_IP_2_لوكاتيون_جلب_سيتي": "IP2Location.database.IP2Location.get_city",
    "IP_2_لوكاتيون_داتاباس_IP_2_لوكاتيون_جلب_كاتيجوري": "IP2Location.database.IP2Location.get_category",
    "IP_2_لوكاتيون_داتاباس_IP_2_لوكاتيون_جلب_كاونتري_شورت": "IP2Location.database.IP2Location.get_country_short",
    "IP_2_لوكاتيون_داتاباس_IP_2_لوكاتيون_جلب_كاونتري_لونج": "IP2Location.database.IP2Location.get_country_long",
    "IP_2_لوكاتيون_داتاباس_IP_2_لوكاتيون_جلب_كل": "IP2Location.database.IP2Location.get_all",
    "IP_2_لوكاتيون_داتاباس_IP_2_لوكاتيون_جلب_لاتيتود": "IP2Location.database.IP2Location.get_latitude",
    "IP_2_لوكاتيون_داتاباس_IP_2_لوكاتيون_جلب_لونجيتود": "IP2Location.database.IP2Location.get_longitude",
    "IP_2_لوكاتيون_داتاباس_IP_2_لوكاتيون_جلب_مك": "IP2Location.database.IP2Location.get_mcc",
    "IP_2_لوكاتيون_داتاباس_IP_2_لوكاتيون_جلب_منك": "IP2Location.database.IP2Location.get_mnc",
    "IP_2_لوكاتيون_داتاباس_IP_2_لوكاتيون_جلب_موبيل_براند": "IP2Location.database.IP2Location.get_mobile_brand",
    "IP_2_لوكاتيون_داتاباس_IP_2_لوكاتيون_جلب_نيتسبيد": "IP2Location.database.IP2Location.get_netspeed",
    "IP_2_لوكاتيون_داتاباس_IP_2_لوكاتيون_جلب_وساج_نوع": "IP2Location.database.IP2Location.get_usage_type",
    "IP_2_لوكاتيون_داتاباس_IP_2_لوكاتيون_جلب_ويثير_اسم": "IP2Location.database.IP2Location.get_weather_name",
    "IP_2_لوكاتيون_داتاباس_IP_2_لوكاتيون_جلب_ويثير_كود": "IP2Location.database.IP2Location.get_weather_code",
    "IP_2_لوكاتيون_داتاباس_IP_2_لوكاتيون_جلب_يد_كود": "IP2Location.database.IP2Location.get_idd_code",
    "IP_2_لوكاتيون_داتاباس_IP_2_لوكاتيون_جلب_يسب": "IP2Location.database.IP2Location.get_isp",
    "IP_2_لوكاتيون_داتاباس_IP_2_لوكاتيون_جلب_يليفاتيون": "IP2Location.database.IP2Location.get_elevation",
    "IP_2_لوكاتيون_داتاباس_IP_2_لوكاتيون_ريكورد": "IP2Location.database.IP2LocationRecord",
    "IP_2_لوكاتيون_داتاباس_IP_2_لوكاتيون_كالك_وف": "IP2Location.database.IP2Location.calc_off",
    "IP_2_لوكاتيون_داتاباس_ب": "IP2Location.database.b",
    "IP_2_لوكاتيون_داتاباس_هتبريكويست": "IP2Location.database.httprequest",
    "IP_2_لوكاتيون_داتاباس_هل_فاليد_يب": "IP2Location.database.is_valid_ip",
    "IP_2_لوكاتيون_داتاباس_هل_يبف_4": "IP2Location.database.is_ipv4",
    "IP_2_لوكاتيون_داتاباس_هل_يبف_6": "IP2Location.database.is_ipv6",
    "IP_2_لوكاتيون_داتاباس_و": "IP2Location.database.u",
    "IP_2_لوكاتيون_داتاباس_ورلينكود": "IP2Location.database.urlencode",
    "IP_2_لوكاتيون_ريجيون_ريجيون": "IP2Location.region.Region",
    "IP_2_لوكاتيون_ريجيون_ريجيون_جلب_ريجيون_كود": "IP2Location.region.Region.get_region_code",
    "IP_2_لوكاتيون_كاونتري_كاونتري": "IP2Location.country.Country",
    "IP_2_لوكاتيون_كاونتري_كاونتري_جلب_كاونتري_معلومات": "IP2Location.country.Country.get_country_info",
    "IP_2_لوكاتيون_ويبسيرفيك_IP_2_لوكاتيون_API_خطأ": "IP2Location.webservice.IP2LocationAPIError",
    "IP_2_لوكاتيون_ويبسيرفيك_IP_2_لوكاتيون_ويب_سيرفيك": "IP2Location.webservice.IP2LocationWebService",
    "IP_2_لوكاتيون_ويبسيرفيك_IP_2_لوكاتيون_ويب_سيرفيك_جيتكريديت": "IP2Location.webservice.IP2LocationWebService.getcredit",
    "IP_2_لوكاتيون_ويبسيرفيك_IP_2_لوكاتيون_ويب_سيرفيك_لوكوب": "IP2Location.webservice.IP2LocationWebService.lookup",
    "IP_2_لوكاتيون_ويبسيرفيك_ب": "IP2Location.webservice.b",
    "IP_2_لوكاتيون_ويبسيرفيك_هتبريكويست": "IP2Location.webservice.httprequest",
    "IP_2_لوكاتيون_ويبسيرفيك_هل_فاليد_يب": "IP2Location.webservice.is_valid_ip",
    "IP_2_لوكاتيون_ويبسيرفيك_هل_يبف_4": "IP2Location.webservice.is_ipv4",
    "IP_2_لوكاتيون_ويبسيرفيك_هل_يبف_6": "IP2Location.webservice.is_ipv6",
    "IP_2_لوكاتيون_ويبسيرفيك_و": "IP2Location.webservice.u",
    "IP_2_لوكاتيون_ويبسيرفيك_ورلينكود": "IP2Location.webservice.urlencode",
    "IP_2_لوكاتيون_يبتولس_IP_2_لوكاتيون_IP_تولس": "IP2Location.iptools.IP2LocationIPTools",
    "IP_2_لوكاتيون_يبتولس_IP_2_لوكاتيون_IP_تولس_ديسيمال_إلى_يبف_4": "IP2Location.iptools.IP2LocationIPTools.decimal_to_ipv4",
    "IP_2_لوكاتيون_يبتولس_IP_2_لوكاتيون_IP_تولس_ديسيمال_إلى_يبف_6": "IP2Location.iptools.IP2LocationIPTools.decimal_to_ipv6",
    "IP_2_لوكاتيون_يبتولس_IP_2_لوكاتيون_IP_تولس_سيدر_إلى_يبف_4": "IP2Location.iptools.IP2LocationIPTools.cidr_to_ipv4",
    "IP_2_لوكاتيون_يبتولس_IP_2_لوكاتيون_IP_تولس_سيدر_إلى_يبف_6": "IP2Location.iptools.IP2LocationIPTools.cidr_to_ipv6",
    "IP_2_لوكاتيون_يبتولس_IP_2_لوكاتيون_IP_تولس_كومبريسيد_يبف_6": "IP2Location.iptools.IP2LocationIPTools.compressed_ipv6",
    "IP_2_لوكاتيون_يبتولس_IP_2_لوكاتيون_IP_تولس_هل_يبف_4": "IP2Location.iptools.IP2LocationIPTools.is_ipv4",
    "IP_2_لوكاتيون_يبتولس_IP_2_لوكاتيون_IP_تولس_هل_يبف_6": "IP2Location.iptools.IP2LocationIPTools.is_ipv6",
    "IP_2_لوكاتيون_يبتولس_IP_2_لوكاتيون_IP_تولس_يبف_4_إلى_ديسيمال": "IP2Location.iptools.IP2LocationIPTools.ipv4_to_decimal",
    "IP_2_لوكاتيون_يبتولس_IP_2_لوكاتيون_IP_تولس_يبف_4_إلى_سيدر": "IP2Location.iptools.IP2LocationIPTools.ipv4_to_cidr",
    "IP_2_لوكاتيون_يبتولس_IP_2_لوكاتيون_IP_تولس_يبف_6_إلى_ديسيمال": "IP2Location.iptools.IP2LocationIPTools.ipv6_to_decimal",
    "IP_2_لوكاتيون_يبتولس_IP_2_لوكاتيون_IP_تولس_يبف_6_إلى_سيدر": "IP2Location.iptools.IP2LocationIPTools.ipv6_to_cidr",
    "IP_2_لوكاتيون_يبتولس_IP_2_لوكاتيون_IP_تولس_يكسباند_يبف_6": "IP2Location.iptools.IP2LocationIPTools.expand_ipv6",
    "IP_2_لوكاتيون_يبتولس_ب": "IP2Location.iptools.b",
    "IP_2_لوكاتيون_يبتولس_هتبريكويست": "IP2Location.iptools.httprequest",
    "IP_2_لوكاتيون_يبتولس_هل_فاليد_يب": "IP2Location.iptools.is_valid_ip",
    "IP_2_لوكاتيون_يبتولس_هل_يبف_4": "IP2Location.iptools.is_ipv4",
    "IP_2_لوكاتيون_يبتولس_هل_يبف_6": "IP2Location.iptools.is_ipv6",
    "IP_2_لوكاتيون_يبتولس_و": "IP2Location.iptools.u",
    "IP_2_لوكاتيون_يبتولس_ورلينكود": "IP2Location.iptools.urlencode",
}

IP2LOCATION_CONSTS = {
    "IP_2_لوكاتيون_داتاباس_MAX_IPV4_RANGE": "IP2Location.database.MAX_IPV4_RANGE",
    "IP_2_لوكاتيون_داتاباس_MAX_IPV6_RANGE": "IP2Location.database.MAX_IPV6_RANGE",
}

IMPORT_MODULES = ['IP2Location', 'IP2Location.country', 'IP2Location.database', 'IP2Location.iptools', 'IP2Location.region', 'IP2Location.webservice']
IMPORT_CHECK = r"(?<![\w.])(?:IP2Location)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

IP2LOCATION_HELP = [
    "# ip2location - مكتبة IP2Location للغة APL",
]

_IP2LOCATION_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ip2location_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in IP2LOCATION_CONSTS:
        return IP2LOCATION_CONSTS[word]
    if word in IP2LOCATION_FUNCS:
        return IP2LOCATION_FUNCS[word] + (open_paren or "")
    return match.group(0)


def IP2LOCATION_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _IP2LOCATION_TOKEN.sub(_ip2location_replace, text)
