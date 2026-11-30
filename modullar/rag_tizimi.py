"""
Modul 6: Embedding va RAG Tizimi (19-dars va 20-dars)
Harf n-grammalari (o'zbek qo'shimchalariga chidamli) va LSA taqqoslash,
manbali javob hamda LLM uchun tayyor prompt generatsiyasi.
"""
import os
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.decomposition import TruncatedSVD
from sklearn.preprocessing import normalize
from sklearn.metrics.pairwise import cosine_similarity


class RAGTizimi:
    def __init__(self, data_dir="data", fayl="python_qollanma.txt", chegara=0.2):
        yol = os.path.join(data_dir, fayl)
        matn = open(yol, encoding="utf-8").read()
        self.bolaklar = [b.strip() for b in matn.split("\n\n") if b.strip()]
        self.chegara = chegara

        self.v = TfidfVectorizer(analyzer="char_wb", ngram_range=(3, 5))
        self.X = self.v.fit_transform(self.bolaklar)

        n_comp = min(8, len(self.bolaklar) - 1)
        self.svd = TruncatedSVD(n_components=n_comp, random_state=0)
        self.E = normalize(self.svd.fit_transform(self.X))

    def qidir(self, savol: str, k=3):
        o = cosine_similarity(self.v.transform([savol]), self.X)[0]
        return [(int(i), float(o[i])) for i in np.argsort(o)[::-1][:k]]

    def javob_ber(self, savol: str, chegara=None):
        ch = self.chegara if chegara is None else chegara
        raqam, oxshashlik = self.qidir(savol, 1)[0]
        if oxshashlik < ch:
            return None
        return {
            "javob": f"{self.bolaklar[raqam]} (Manba: {raqam + 1}-bo'lak)",
            "manba": raqam + 1,
            "oxshashlik": round(oxshashlik, 3),
        }

    def prompt_yasa(self, savol: str) -> str:
        qatorlar = [
            'Quyidagi matnlar asosida savolga qisqa javob bering. Matnda javob bo\'lmasa, "bilmayman" deng.',
            "",
        ]
        for n, (i, _) in enumerate(self.qidir(savol, k=3), start=1):
            qatorlar.append(f"[{n}] {self.bolaklar[i]}")
        qatorlar += ["", f"Savol: {savol}", "Javob:"]
        return "\n".join(qatorlar)
