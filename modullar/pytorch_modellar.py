"""
Modul 5: PyTorch Neyron Tarmoqlar (16-dars)
1) Bitta neyron (nn.Linear) — imtihondan o'tish ehtimoli
2) Ko'p qatlamli tarmoq (MLP) — 8x8 qo'lyozma raqamlarni tanish
"""
import os
import pandas as pd
import torch
import torch.nn as nn
from sklearn.model_selection import train_test_split
from sklearn.datasets import load_digits

torch.set_num_threads(2)


class PyTorchNeyronlar:
    def __init__(self, data_dir="data"):
        # 1. Imtihon bitta neyroni
        df = pd.read_csv(os.path.join(data_dir, "imtihon.csv"))
        df["otdi"] = (df["ball"] >= 60).astype(int)
        tr, te = train_test_split(df, test_size=0.25, random_state=3)
        X_tr = torch.tensor(tr[["soat"]].values, dtype=torch.float32)
        y_tr = torch.tensor(tr[["otdi"]].values, dtype=torch.float32)
        X_te = torch.tensor(te[["soat"]].values, dtype=torch.float32)
        y_te = torch.tensor(te[["otdi"]].values, dtype=torch.float32)

        torch.manual_seed(0)
        self.imtihon_neyron = nn.Linear(1, 1)
        loss_fn = nn.BCEWithLogitsLoss()
        opt = torch.optim.SGD(self.imtihon_neyron.parameters(), lr=0.5)
        for _ in range(1000):
            opt.zero_grad()
            loss = loss_fn(self.imtihon_neyron(X_tr), y_tr)
            loss.backward()
            opt.step()

        with torch.no_grad():
            bashorat = (torch.sigmoid(self.imtihon_neyron(X_te)) >= 0.5).float()
            self.imtihon_aniqlik = round(float((bashorat == y_te).float().mean().item()), 3)
            self.w = round(float(self.imtihon_neyron.weight.item()), 2)
            self.b = round(float(self.imtihon_neyron.bias.item()), 2)

        # 2. Raqamlarni taniydigan MLP tarmoq
        raqamlar = load_digits()
        X_tr6, X_te6, y_tr6, y_te6 = train_test_split(
            raqamlar.data / 16.0, raqamlar.target, test_size=0.25, random_state=0
        )
        X_tr6 = torch.tensor(X_tr6, dtype=torch.float32)
        self.X_te6 = torch.tensor(X_te6, dtype=torch.float32)
        y_tr6 = torch.tensor(y_tr6, dtype=torch.long)
        self.y_te6 = torch.tensor(y_te6, dtype=torch.long)

        torch.manual_seed(0)
        self.raqam_tarmoq = nn.Sequential(
            nn.Linear(64, 32),
            nn.ReLU(),
            nn.Linear(32, 10),
        )
        loss_fn6 = nn.CrossEntropyLoss()
        opt6 = torch.optim.Adam(self.raqam_tarmoq.parameters(), lr=0.01)
        for _ in range(200):
            opt6.zero_grad()
            loss6 = loss_fn6(self.raqam_tarmoq(X_tr6), y_tr6)
            loss6.backward()
            opt6.step()

        with torch.no_grad():
            pred6 = self.raqam_tarmoq(self.X_te6).argmax(dim=1)
            self.raqam_aniqlik = round(float((pred6 == self.y_te6).float().mean().item()), 3)

    def imtihon_ehtimoli(self, soat: float) -> float:
        with torch.no_grad():
            val = torch.sigmoid(self.imtihon_neyron(torch.tensor([[float(soat)]]))).item()
        return round(float(val), 3)

    def raqam_tani(self, test_indeks: int = 0) -> dict:
        idx = test_indeks % len(self.X_te6)
        with torch.no_grad():
            bashorat = int(self.raqam_tarmoq(self.X_te6[idx:idx + 1]).argmax().item())
        return {
            "indeks": idx,
            "haqiqiy": int(self.y_te6[idx].item()),
            "bashorat": bashorat,
        }
