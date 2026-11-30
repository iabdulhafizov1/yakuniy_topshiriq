"""
Modul 1: Klassifikatsiya va Regressiya (04-dars va 20-dars)
Imtihon bali/o'tish bashorati va yetkazish vaqti/kechikish bashorati.
"""
import os
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.neighbors import KNeighborsRegressor, KNeighborsClassifier
from sklearn.tree import DecisionTreeRegressor, DecisionTreeClassifier
from sklearn.metrics import mean_absolute_error, accuracy_score


class ImtihonBashoratchisi:
    def __init__(self, data_dir="data"):
        df = pd.read_csv(os.path.join(data_dir, "imtihon.csv"))
        df["otdi"] = (df["ball"] >= 60).astype(int)
        self.df = df
        self.train, self.test = train_test_split(df, test_size=0.25, random_state=3)

        self.reg_modellar = {
            "Chiziqli": LinearRegression(),
            "KNN (k=5)": KNeighborsRegressor(n_neighbors=5),
            "Daraxt (d=2)": DecisionTreeRegressor(max_depth=2, random_state=0),
        }
        self.reg_mae = {}
        X_tr = self.train[["soat", "davomat"]]
        X_te = self.test[["soat", "davomat"]]
        for nom, model in self.reg_modellar.items():
            model.fit(X_tr, self.train["ball"])
            self.reg_mae[nom] = round(float(mean_absolute_error(self.test["ball"], model.predict(X_te))), 2)

        self.eng_yaxshi_reg_nomi = min(self.reg_mae, key=self.reg_mae.get)
        self.eng_yaxshi_reg = self.reg_modellar[self.eng_yaxshi_reg_nomi]

        self.clf_modellar = {
            "KNN (k=5)": KNeighborsClassifier(n_neighbors=5),
            "Daraxt (d=2)": DecisionTreeClassifier(max_depth=2, random_state=0),
        }
        self.clf_acc = {}
        for nom, model in self.clf_modellar.items():
            model.fit(X_tr, self.train["otdi"])
            self.clf_acc[nom] = round(float(accuracy_score(self.test["otdi"], model.predict(X_te))), 3)

        self.eng_yaxshi_clf_nomi = max(self.clf_acc, key=self.clf_acc.get)
        self.eng_yaxshi_clf = self.clf_modellar[self.eng_yaxshi_clf_nomi]

    def bashorat_qil(self, soat: float, davomat: float = 80.0) -> dict:
        x = pd.DataFrame({"soat": [soat], "davomat": [davomat]})
        ball = float(self.eng_yaxshi_reg.predict(x)[0])
        otdi = int(self.eng_yaxshi_clf.predict(x)[0])
        return {
            "ball": round(ball, 1),
            "otdi": otdi,
            "holat": "O'tadi" if otdi == 1 else "O'tmaydi",
        }


class YetkazishBashoratchisi:
    def __init__(self, data_dir="data"):
        df = pd.read_csv(os.path.join(data_dir, "yetkazish.csv"))
        df["kechikdi"] = (df["daqiqa"] > 30).astype(int)
        self.df = df
        self.train, self.test = train_test_split(df, test_size=0.25, random_state=7)
        X_tr, X_te = self.train[["km"]], self.test[["km"]]

        self.reg_modellar = {
            "Chiziqli": LinearRegression(),
            "KNN (k=5)": KNeighborsRegressor(n_neighbors=5),
            "Daraxt (d=2)": DecisionTreeRegressor(max_depth=2, random_state=0),
        }
        self.reg_mae = {}
        for nom, model in self.reg_modellar.items():
            model.fit(X_tr, self.train["daqiqa"])
            self.reg_mae[nom] = round(float(mean_absolute_error(self.test["daqiqa"], model.predict(X_te))), 2)

        self.eng_yaxshi_reg_nomi = min(self.reg_mae, key=self.reg_mae.get)
        self.eng_yaxshi_reg = self.reg_modellar[self.eng_yaxshi_reg_nomi]

        self.clf_modellar = {
            "Logistik": LogisticRegression(),
            "KNN (k=5)": KNeighborsClassifier(n_neighbors=5),
            "Daraxt (d=2)": DecisionTreeClassifier(max_depth=2, random_state=0),
        }
        self.clf_acc = {}
        for nom, model in self.clf_modellar.items():
            model.fit(X_tr, self.train["kechikdi"])
            self.clf_acc[nom] = round(float(accuracy_score(self.test["kechikdi"], model.predict(X_te))), 3)

        self.eng_yaxshi_clf_nomi = max(self.clf_acc, key=self.clf_acc.get)
        self.eng_yaxshi_clf = self.clf_modellar[self.eng_yaxshi_clf_nomi]

    def bashorat_qil(self, km: float) -> dict:
        x = pd.DataFrame({"km": [km]})
        daqiqa = float(self.eng_yaxshi_reg.predict(x)[0])
        kechikdi = int(self.eng_yaxshi_clf.predict(x)[0])
        return {
            "daqiqa": round(daqiqa, 1),
            "kechikdi": kechikdi,
            "holat": "Kechikadi (>30 daq)" if kechikdi == 1 else "Vaqtida yetadi",
        }
