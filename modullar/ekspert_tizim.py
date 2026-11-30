"""
Modul 2: Ekspert Tizim (06-dars va 20-dars)
To'g'ri zanjirli (forward-chaining) qoidalar bazasi: kompyuter va internet diagnostikasi.
"""

QOIDALAR = [
    # Kompyuter ustasi qoidalari
    {"agar": ["yoqilmaydi", "chiroq_yonmaydi"], "unda": "quvvat_yoq"},
    {"agar": ["quvvat_yoq", "kabel_ulangan"], "unda": "quvvat_bloki_nosoz"},
    {"agar": ["quvvat_yoq", "kabel_ulanmagan"], "unda": "kabelni_ulang"},
    {"agar": ["yoqiladi", "ekran_qora"], "unda": "monitor_muammosi"},
    {"agar": ["monitor_muammosi", "monitor_chirogi_yonmaydi"], "unda": "monitorni_yoqing"},
    {"agar": ["monitor_muammosi", "monitor_chirogi_yonadi"], "unda": "monitor_kabelini_tekshiring"},
    # Internet ustasi qoidalari
    {"agar": ["internet_yoq", "boshqa_qurilmada_ham_yoq"], "unda": "muammo_routerda"},
    {"agar": ["internet_yoq", "boshqa_qurilmada_ishlaydi"], "unda": "muammo_qurilmada"},
    {"agar": ["muammo_routerda", "router_chirogi_qizil"], "unda": "provayderga_qongiroq_qiling"},
    {"agar": ["muammo_routerda", "router_chirogi_yashil"], "unda": "routerni_qayta_yoqing"},
    {"agar": ["muammo_qurilmada", "wifi_ulanmagan"], "unda": "wifi_parolini_tekshiring"},
]

TAVSIYALAR = {
    "quvvat_bloki_nosoz": "Quvvat blokini ustaxonada tekshirtiring.",
    "kabelni_ulang": "Quvvat kabelini rozetkaga ulang.",
    "monitorni_yoqing": "Monitor tugmasini bosib yoqing.",
    "monitor_kabelini_tekshiring": "Monitor kabelini kompyuterga mahkam ulang.",
    "provayderga_qongiroq_qiling": "Provayderga qo'ng'iroq qiling: tarmoqda uzilish bo'lishi mumkin.",
    "routerni_qayta_yoqing": "Routerni o'chirib, 30 soniyadan keyin qayta yoqing.",
    "wifi_parolini_tekshiring": "Wi-Fi parolini tekshirib, qayta ulaning.",
}


def bajarildimi(shartlar, faktlar):
    return all(s in faktlar for s in shartlar)


def xulosa_chiqar(faktlar, qoidalar=None):
    if qoidalar is None:
        qoidalar = QOIDALAR
    faktlar = list(faktlar)
    izohlar = []
    yangi_bor = True
    while yangi_bor:
        yangi_bor = False
        for q in qoidalar:
            if bajarildimi(q["agar"], faktlar) and q["unda"] not in faktlar:
                faktlar.append(q["unda"])
                izohlar.append(f"{' VA '.join(q['agar'])} -> {q['unda']}")
                yangi_bor = True
    return faktlar, izohlar


def tashxis_qoy(faktlar):
    barcha_faktlar, izohlar = xulosa_chiqar(faktlar)
    tavsiyalar = [TAVSIYALAR[f] for f in barcha_faktlar if f in TAVSIYALAR]
    if not tavsiyalar:
        tavsiyalar = ["Tizim bu holat bo'yicha aniq qoida topmadi — ustaga murojaat qiling."]
    return {
        "izohlar": izohlar,
        "tavsiyalar": tavsiyalar,
    }
