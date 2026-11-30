# SIT404 — Intellektual Super-Agent (Umumiy Loyiha)

Ushbu loyiha **Sun'iy intellekt texnologiyalari (SIT404)** kursining barcha laboratoriya mashg'ulotlarini bitta yaxlit, modulli **Super-Agent** tizimiga birlashtiradi.

## Loyiha tarkibi

| Modul | Fayl | Qaysi laboratoriya | Vazifasi |
|---|---|---|---|
| ML Modellar | `modullar/ml_modellar.py` | 04, 20 | Imtihon (`imtihon.csv`) va yetkazish (`yetkazish.csv`) uchun regressiya va klassifikatsiya |
| Ekspert Tizim | `modullar/ekspert_tizim.py` | 06, 20 | Kompyuter va internet nosozliklarini zanjirli qoidalar bilan aniqlash |
| Kayfiyat Tahlili | `modullar/kayfiyat_tahlili.py` | 10, 11, 20 | Kafe sharhlari (`kafe.csv`) kayfiyatini va aralash fikrlarni qismlab baholash |
| FAQ Qidiruv | `modullar/faq_qidiruv.py` | 15, 20 | `xatolar_faq.csv` da TF-IDF va kosinus o'xshashlik bilan javob qidirish |
| PyTorch Neyronlar | `modullar/pytorch_modellar.py` | 16 | `nn.Linear` (imtihon) va `nn.Sequential` MLP (8x8 raqamlar) |
| RAG Tizimi | `modullar/rag_tizimi.py` | 19, 20 | `python_qollanma.txt` da harf n-grammalari + manbali javob + LLM prompt |
| Labirint Agenti | `modullar/labirint_agent.py` | 20 | `labirint.txt` da BFS va Q-learning taqqoslash |
| Super-Agent | `modullar/super_agent.py` | 17 | Xavfsiz kalkulyator, sana va barcha modullarni marshrutlash |

## Ishga tushirish

```bash
pip install numpy pandas scikit-learn torch
python main.py --demo
```

Interaktiv suhbat rejimi uchun:
```bash
python main.py
```

Jupyter Notebook varianti: `SIT404_Umumiy_Loyiha.ipynb`.
