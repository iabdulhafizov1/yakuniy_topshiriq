"""
Modul 4: TF-IDF FAQ Qidiruvchi (15-dars va 20-dars)
Python xatolari bo'yicha bilimlar bazasidan kosinus o'xshashlik bilan javob qidirish.
"""
import os
import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


class FAQQidiruvchi:
    def __init__(self, data_dir="data", chegara=0.4):
        self.faq = pd.read_csv(os.path.join(data_dir, "xatolar_faq.csv"))
        self.chegara = chegara
        self.v = TfidfVectorizer(token_pattern=r"[\w']+")
        self.X = self.v.fit_transform(self.faq["savol"])

    def eng_oxshash(self, savol: str):
        o = cosine_similarity(self.v.transform([savol]), self.X)[0]
        i = int(o.argmax())
        return i, float(o[i])

    def top_k(self, savol: str, k=3):
        o = cosine_similarity(self.v.transform([savol]), self.X)[0]
        indekslar = np.argsort(o)[::-1][:k]
        return [(int(i), round(float(o[i]), 3), self.faq["savol"][int(i)]) for i in indekslar]

    def javob_ber(self, savol: str, chegara=None):
        ch = self.chegara if chegara is None else chegara
        i, oxshashlik = self.eng_oxshash(savol)
        if oxshashlik < ch:
            return None
        return {
            "topilgan_savol": self.faq["savol"][i],
            "javob": self.faq["javob"][i],
            "oxshashlik": round(oxshashlik, 3),
        }
