"""
SIT404 — Yagona Sun'iy Intellekt Loyihasi (Super-Agent)
Ishga tushirish:
    python main.py --demo      # Barcha modullarni avtomatik sinovdan o'tkazish
    python main.py             # Interaktiv suhbat rejimi
"""
import argparse
from modullar.super_agent import SuperAgent


def demo_ishga_tushir(agent: SuperAgent):
    print("=" * 65)
    print("SIT404 UMUMIY LOYIHA — MODELLAR BAHOLASH HISOBOTI")
    print("=" * 65)
    for nom, qiymat in agent.hisobot().items():
        print(f"• {nom}: {qiymat}")

    print("\n" + "=" * 65)
    print("SUPER-AGENT JONLI SINOV (BARCHA VOSITALAR)")
    print("=" * 65)
    sinov_savollar = [
        "12 * 7 nechchi?",
        "Bugun nechanchi sana?",
        "Imtihonga 6 soat tayyorlandim, 85% davomat bilan o'tamanmi?",
        "8 km masofaga ovqat yetkazish kechikadimi?",
        "internet_yoq boshqa_qurilmada_ham_yoq router_chirogi_yashil",
        "Sharh: Ovqat juda mazali lekin xizmat yomon",
        "Imtihonda 2 soat qoldi, IndentationError qanday tuzatiladi?",
        "Fayllarni qanday o'qiymiz?",
        "Labirintda eng qisqa yo'lni top",
        "Ertaga futbol bormi?",
    ]
    for savol in sinov_savollar:
        agent.sorov(savol, jurnal=True)


def interaktiv_rejim(agent: SuperAgent):
    print("SIT404 Super-Agent tayyor! Chiqish uchun 'chiqish' yozing.")
    print("Misollar: '15 * 4', 'Imtihonga 5 soat tayyorlandim', '8 km yetkazish', 'Sharh: Ovqat mazali', 'Labirint'")
    while True:
        try:
            savol = input("\nSiz > ").strip()
        except (EOFError, KeyboardInterrupt):
            break
        if not savol or savol.lower() in {"chiqish", "exit", "quit"}:
            print("Xayr!")
            break
        agent.sorov(savol, jurnal=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="SIT404 Umumiy SI Loyihasi")
    parser.add_argument("--demo", action="store_true", help="Barcha modullarni avtomatik namoyish etish")
    args = parser.parse_args()

    agent = SuperAgent(data_dir="data")
    if args.demo:
        demo_ishga_tushir(agent)
    else:
        demo_ishga_tushir(agent)
        interaktiv_rejim(agent)
