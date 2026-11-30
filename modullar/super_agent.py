"""
Modul 8: Super-Agent (17-dars va barcha modullar integratsiyasi)
Savolni tahlil qilib, kerakli vositani tanlaydi, ishga tushiradi va jurnal yuritadi.
"""
import re
import operator
from datetime import date

from .ml_modellar import ImtihonBashoratchisi, YetkazishBashoratchisi
from .ekspert_tizim import tashxis_qoy
from .kayfiyat_tahlili import KayfiyatTahlilchisi
from .faq_qidiruv import FAQQidiruvchi
from .pytorch_modellar import PyTorchNeyronlar
from .rag_tizimi import RAGTizimi
from .labirint_agent import LabirintAgenti

IFODA = r"(\d+(?:\.\d+)?)\s*([+\-*/])\s*(\d+(?:\.\d+)?)"
AMALLAR = {
    "+": operator.add,
    "-": operator.sub,
    "*": operator.mul,
    "/": operator.truediv,
}


def xavfsiz_kalkulyator(savol: str):
    m = re.search(IFODA, savol)
    if m is None:
        return None
    a = float(m.group(1))
    amal = m.group(2)
    b = float(m.group(3))
    if amal == "/" and b == 0:
        return None
    return AMALLAR[amal](a, b)


def son_top(savol: str, kalit: str):
    m = re.search(rf"(\d+(?:\.\d+)?)\s*{kalit}", savol.lower())
    return float(m.group(1)) if m else None


class SuperAgent:
    """Barcha SIT404 laboratoriya modullarini birlashtirgan intellektual agent."""

    def __init__(self, data_dir="data"):
        self.imtihon_ml = ImtihonBashoratchisi(data_dir)
        self.yetkazish_ml = YetkazishBashoratchisi(data_dir)
        self.kayfiyat = KayfiyatTahlilchisi(data_dir)
        self.faq = FAQQidiruvchi(data_dir)
        self.pytorch = PyTorchNeyronlar(data_dir)
        self.rag = RAGTizimi(data_dir)
        self.labirint = LabirintAgenti(data_dir)

    def tanla(self, savol: str) -> str:
        s = savol.lower()

        # 1. Xavfsiz kalkulyator
        if re.search(IFODA, s):
            return "kalkulyator"

        # 2. Sana
        if "sana" in s or "nechanchi" in s or "bugun" in s:
            return "sana"

        # 3. Labirint
        if "labirint" in s or "eng qisqa yo'l" in s:
            return "labirint"

        # 4. Ekspert tizim (kompyuter / internet nosozligi)
        ekspert_kalitlar = [
            "yoqilmaydi", "ekran_qora", "internet_yoq",
            "router", "monitor", "chiroq", "wifi", "kabel"
        ]
        if any(k in s for k in ekspert_kalitlar):
            return "ekspert"

        # 5. Yetkazish bashorati (km berilgan bo'lsa)
        if son_top(s, "km") is not None and any(k in s for k in ["yetkaz", "kechik", "buyurtma", "daqiqa", "masofa"]):
            return "yetkazish"

        # 6. Sharh kayfiyatini tahlil qilish
        if any(k in s for k in ["sharh:", "kayfiyat:", "kafe:", "bahola:"]):
            return "kayfiyat"

        # 7. Python xatolari FAQ vs RAG (xato so'zi yoki yuqori FAQ mosligi)
        faq_res = self.faq.javob_ber(savol)
        rag_res = self.rag.javob_ber(savol)
        if faq_res is not None and ("error" in s or "xato" in s or (rag_res is None and faq_res["oxshashlik"] >= 0.55)):
            return "faq"

        # 8. Imtihon bashorati (ML + PyTorch neyron)
        if son_top(s, "soat") is not None and "imtihon" in s:
            return "imtihon"

        # 9. Python qo'llanmasi bo'yicha RAG qidiruv
        if rag_res is not None:
            return "rag"

        if faq_res is not None:
            return "faq"

        return "yoq"

    def sorov(self, savol: str, jurnal=True) -> dict:
        vosita = self.tanla(savol)
        s = savol.lower()

        if vosita == "kalkulyator":
            natija = xavfsiz_kalkulyator(savol)
            javob = f"Hisob natijasi: {natija}" if natija is not None else "Nolga bo'lib bo'lmaydi."

        elif vosita == "sana":
            javob = f"Bugungi sana: {date.today().isoformat()}"

        elif vosita == "labirint":
            res = self.labirint.xulosa()
            javob = (
                f"BFS eng qisqa yo'l: {res['bfs_qadamlar']} qadam | "
                f"Q-learning: {res['q_learning_qadamlar']} qadam | "
                f"Yo'l boshi -> oxiri: {res['yol'][0]} ... {res['yol'][-1]}"
            )

        elif vosita == "ekspert":
            faktlar = [f.strip() for f in re.split(r"[,\s]+", s) if f.strip()]
            res = tashxis_qoy(faktlar)
            izoh = "; ".join(res["izohlar"]) if res["izohlar"] else "qoida zanjiri ishlamadi"
            javob = f"Tavsiya: {' | '.join(res['tavsiyalar'])} (Zanjir: {izoh})"

        elif vosita == "yetkazish":
            km = son_top(s, "km")
            res = self.yetkazish_ml.bashorat_qil(km)
            javob = f"{km} km uchun taxminiy vaqt: {res['daqiqa']} daqiqa ({res['holat']})."

        elif vosita == "kayfiyat":
            matn = savol.split(":", 1)[1].strip() if ":" in savol else savol
            res = self.kayfiyat.tahlil_qil(matn)
            if len(res["qismlar"]) > 1:
                q_str = ", ".join(f"'{q['matn']}' -> {q['yorliq']}" for q in res["qismlar"])
                javob = f"Aralash sharh tahlili: {q_str}"
            else:
                javob = f"Kayfiyat: {res['umumiy_yorliq']} (ijobiy ehtimoli: {res['ijobiy_ehtimol']})"

        elif vosita == "faq":
            res = self.faq.javob_ber(savol)
            javob = f"{res['javob']} (O'xshashlik: {res['oxshashlik']})"

        elif vosita == "imtihon":
            soat = son_top(s, "soat")
            davomat = son_top(s, "%") or 80.0
            ml_res = self.imtihon_ml.bashorat_qil(soat, davomat)
            nn_ehtimol = self.pytorch.imtihon_ehtimoli(soat)
            javob = (
                f"{soat} soat (davomat {davomat}%): ML bashorati = {ml_res['ball']} ball ({ml_res['holat']}); "
                f"PyTorch neyron o'tish ehtimoli = {nn_ehtimol}"
            )

        elif vosita == "rag":
            res = self.rag.javob_ber(savol)
            javob = res["javob"]

        else:
            javob = "Kechirasiz, bu savol uchun mos vosita topilmadi."

        if jurnal:
            print(f"Savol : {savol}")
            print(f"  Vosita : {vosita}")
            print(f"  Javob  : {javob}\n")

        return {"savol": savol, "vosita": vosita, "javob": javob}

    def hisobot(self) -> dict:
        return {
            "Imtihon Regressiya MAE": self.imtihon_ml.reg_mae,
            "Imtihon Klassifikatsiya Aniqlik": self.imtihon_ml.clf_acc,
            "Yetkazish Regressiya MAE": self.yetkazish_ml.reg_mae,
            "Yetkazish Klassifikatsiya Aniqlik": self.yetkazish_ml.clf_acc,
            "Kafe Kayfiyat Aniqlik": self.kayfiyat.aniqlik,
            "PyTorch Imtihon Neyron Aniqlik": self.pytorch.imtihon_aniqlik,
            "PyTorch Raqamlar MLP Aniqlik": self.pytorch.raqam_aniqlik,
            "Labirint BFS vs Q-learning": {
                "bfs": len(self.labirint.bfs_yol) - 1,
                "q_learning": len(self.labirint.q_yol) - 1,
            },
        }
