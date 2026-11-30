"""
Modul 3: Matn Kayfiyati Tahlili (10, 11-dars va 20-dars)
O'zbekcha kafe sharhlarida o'qitilgan CountVectorizer + LogisticRegression modeli
va aralash fikrlarni qismlab tahlil qilish funksiyasi.
"""
import os
import re
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score


class KayfiyatTahlilchisi:
    def __init__(self, data_dir="data"):
        df = pd.read_csv(os.path.join(data_dir, "kafe.csv"))
        self.df = df
        train, test = train_test_split(df, test_size=0.25, random_state=42, stratify=df["baho"])

        # 1. Test qismda halol baholash
        eval_vec = CountVectorizer()
        X_tr = eval_vec.fit_transform(train["matn"])
        X_te = eval_vec.transform(test["matn"])
        eval_model = LogisticRegression(max_iter=500)
        eval_model.fit(X_tr, train["baho"])
        self.aniqlik = round(float(accuracy_score(test["baho"], eval_model.predict(X_te))), 3)

        # 2. Amaliy ishlatish uchun barcha 60 ta sharhda yakuniy modelni o'qitish
        self.vectorizer = CountVectorizer()
        X_all = self.vectorizer.fit_transform(df["matn"])
        self.model = LogisticRegression(max_iter=500)
        self.model.fit(X_all, df["baho"])

    @staticmethod
    def qismlab(matn: str):
        qismlar = re.split(r"\s+(?:lekin|ammo|biroq|but)\s+", matn, flags=re.IGNORECASE)
        return [q.strip() for q in qismlar if q.strip()]

    def tahlil_qil(self, matn: str) -> dict:
        qismlar = self.qismlab(matn)
        qism_natijalar = []
        for q in qismlar:
            vec = self.vectorizer.transform([q])
            ehtimol = float(self.model.predict_proba(vec)[0][1])
            sinf = int(ehtimol >= 0.5)
            qism_natijalar.append({
                "matn": q,
                "sinf": sinf,
                "yorliq": "IJOBIY" if sinf == 1 else "SALBIY",
                "ijobiy_ehtimol": round(ehtimol, 3),
            })

        umumiy_vec = self.vectorizer.transform([matn])
        umumiy_ehtimol = float(self.model.predict_proba(umumiy_vec)[0][1])
        umumiy_sinf = int(umumiy_ehtimol >= 0.5)
        return {
            "umumiy_sinf": umumiy_sinf,
            "umumiy_yorliq": "IJOBIY" if umumiy_sinf == 1 else "SALBIY",
            "ijobiy_ehtimol": round(umumiy_ehtimol, 3),
            "qismlar": qism_natijalar,
        }
