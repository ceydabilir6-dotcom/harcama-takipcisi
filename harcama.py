"""Harcama Takipçisi — Tkinter tabanlı Windows masaüstü uygulaması."""

from collections import defaultdict
from decimal import Decimal, InvalidOperation
from pathlib import Path
import json
import os
import re
import tempfile
import tkinter as tk
from tkinter import filedialog, messagebox, ttk

DATA = Path(os.environ.get("LOCALAPPDATA", Path.home())) / "HarcamaTakipcisi" / "harcamalar.json"
CATEGORIES = ("Market", "Yemek", "Ulaşım", "Fatura", "Sağlık", "Alışveriş", "Diğer")
BG, INK, MUTED, TEAL = "#EDF2F5", "#142D39", "#47616B", "#105B56"
BORDER = "#D8E4E8"


def amount(value):
    if not isinstance(value, (str, int, float, Decimal)) or isinstance(value, bool):
        raise ValueError("Geçersiz tutar.")
    try:
        result = Decimal(str(value))
    except InvalidOperation as error:
        raise ValueError("Geçersiz tutar.") from error
    if not result.is_finite() or result <= 0:
        raise ValueError("Tutar sıfırdan büyük olmalı.")
    return result


def parse_amount(value):
    value = value.strip()
    if re.fullmatch(r"[0-9]{1,3}(\.[0-9]{3})+,[0-9]{1,2}", value):
        value = value.replace(".", "")
    if not re.fullmatch(r"[0-9]{1,15}([.,][0-9]{1,2})?", value):
        raise ValueError("Geçerli bir tutar gir. Örnek 125,50")
    return amount(value.replace(",", "."))


def money(value):
    return f"{value:,.2f}".translate(str.maketrans(",.", ".,")) + " TL"


def read_records(path):
    data = json.loads(path.read_text(encoding="utf-8-sig"), parse_float=Decimal)
    if not isinstance(data, list):
        raise ValueError("Dosya bir harcama listesi içermiyor.")
    records = []
    for index, row in enumerate(data, 1):
        try:
            description, category = row["aciklama"], row["kategori"]
            if not isinstance(description, str) or not isinstance(category, str):
                raise ValueError
            records.append(dict(aciklama=description, kategori=category, tutar=amount(row["tutar"])))
        except (KeyError, TypeError, ValueError) as error:
            raise ValueError(f"{index}. harcama kaydı geçersiz.") from error
    return records


def save_records(path, records):
    path.parent.mkdir(parents=True, exist_ok=True)
    temp_path = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="w", encoding="utf-8", dir=path.parent, suffix=".tmp", delete=False
        ) as stream:
            temp_path = Path(stream.name)
            # Tutarları eski Python sürümüyle uyumlu JSON sayıları olarak yaz.
            stream.write("[\n")
            for index, row in enumerate(records):
                if index:
                    stream.write(",\n")
                fields = json.dumps(
                    {"aciklama": row["aciklama"], "kategori": row["kategori"]}, ensure_ascii=False
                )
                stream.write(f'  {fields[:-1]}, "tutar": {row["tutar"]:f}}}')
            stream.write("\n]\n")
        temp_path.replace(path)
    finally:
        if temp_path is not None:
            temp_path.unlink(missing_ok=True)


def category_name(value):
    return value.strip() or "Kategorisiz"


def category_key(value):
    return category_name(value).translate(str.maketrans({"I": "ı", "İ": "i"})).casefold()


def summarize(records):
    names = {category_key(name): name for name in CATEGORIES}
    totals = defaultdict(Decimal)
    for row in records:
        key = category_key(row["kategori"])
        names.setdefault(key, category_name(row["kategori"]))
        totals[key] += row["tutar"]
    return sorted(((names[key], total) for key, total in totals.items()), key=lambda pair: -pair[1])


class App:
    def __init__(self, root, records, path=DATA):
        self.root, self.records, self.path = root, records, path
        root.title("Harcama Takipçisi")
        width = min(1080, int(root.winfo_screenwidth() * 0.94))
        height = min(730, int(root.winfo_screenheight() * 0.88))
        root.geometry(f"{width}x{height}+{(root.winfo_screenwidth()-width)//2}+{max(0, (root.winfo_screenheight()-height)//2)}")
        root.minsize(760, 550)
        root.configure(bg=BG)
        self.setup_styles()
        self.build()
        self.refresh()

    def setup_styles(self):
        style = ttk.Style(self.root)
        style.theme_use("clam")
        style.configure(".", font=("Segoe UI", 10))
        style.configure("TButton", padding=(13, 7), background="#E3EFEE", foreground=TEAL)
        style.configure("Primary.TButton", background=TEAL, foreground="white")
        style.map("Primary.TButton", background=[("pressed", "#08453F"), ("active", "#16726A")])
        style.configure("Delete.TButton", background="#F9EBED", foreground="#8C2B3D")
        style.map("Delete.TButton", foreground=[("disabled", "#74565B")])
        style.configure("TEntry", padding=7)
        style.configure("TCombobox", padding=7)
        style.configure("Treeview", rowheight=31, background="white", fieldbackground="white", foreground=INK)
        style.configure("Treeview.Heading", background="#EAF1F3", foreground=INK, padding=7, font=("Segoe UI", 10, "bold"))
        style.map("Treeview", background=[("selected", TEAL)], foreground=[("selected", "white")])
        style.configure("Horizontal.TProgressbar", background="#268E80", troughcolor="#E1EFED", bordercolor="#E1EFED")

    @staticmethod
    def label(parent, text="", size=10, color=INK, background="white", bold=False, **options):
        return tk.Label(parent, text=text, bg=background, fg=color, anchor="w",
                        font=("Segoe UI", size, "bold" if bold else "normal"), **options)

    @staticmethod
    def card(parent, color="white"):
        return tk.Frame(parent, bg=color, padx=15, pady=11, highlightthickness=1,
                        highlightbackground=BORDER if color == "white" else color)

    def build(self):
        page = tk.Frame(self.root, bg=BG, padx=23, pady=19)
        page.pack(fill="both", expand=True)
        header = tk.Frame(page, bg=BG)
        header.pack(fill="x", pady=(0, 13))
        self.label(header, "Harcama Takipçisi", 25, background=BG, bold=True).pack(side="left")
        ttk.Button(header, text="JSON içe aktar", command=self.import_records).pack(side="right")

        summary = tk.Frame(page, bg=BG)
        summary.pack(fill="x", pady=(0, 12))
        self.metrics = []
        for column, title in enumerate(("Toplam harcama", "Harcama sayısı", "Kategori sayısı")):
            summary.columnconfigure(column, weight=1, uniform="summary")
            color = TEAL if column == 0 else "white"
            card = self.card(summary, color)
            card.grid(row=0, column=column, sticky="nsew", padx=(0, 8) if column < 2 else 0)
            self.label(card, title, color="#DCEFEA" if column == 0 else MUTED, background=color).pack(fill="x")
            value = self.label(card, size=22, color="white" if column == 0 else INK, background=color, bold=True)
            value.pack(fill="x")
            self.metrics.append(value)

        form = self.card(page)
        form.pack(fill="x", pady=(0, 12))
        self.label(form, "Yeni harcama", 14, bold=True).grid(row=0, column=0, columnspan=4, sticky="w", pady=(0, 6))
        form.columnconfigure(0, weight=3)
        form.columnconfigure(1, weight=2)
        for column, title in enumerate(("Açıklama", "Kategori", "Tutar (TL)")):
            self.label(form, title).grid(row=1, column=column, sticky="w", pady=(0, 3))
        self.description = ttk.Entry(form)
        self.category = ttk.Combobox(form)
        self.cost = ttk.Entry(form, width=15)
        for column, field in enumerate((self.description, self.category, self.cost)):
            field.grid(row=2, column=column, sticky="ew", padx=(0, 10))
            field.bind("<Return>", self.add_record)
        ttk.Button(form, text="Harcama ekle", style="Primary.TButton",
                   command=self.add_record).grid(row=2, column=3, sticky="ew")
        self.status = self.label(form, color=MUTED, wraplength=660, justify="left")
        self.status.grid(row=3, column=0, columnspan=4, sticky="ew", pady=(5, 0))
        self.description.focus_set()

        panels = tk.Frame(page, bg=BG)
        panels.pack(fill="both", expand=True)
        panels.columnconfigure(0, weight=2, uniform="panels")
        panels.columnconfigure(1, weight=1, uniform="panels")
        panels.rowconfigure(0, weight=1)
        history = self.card(panels)
        history.grid(row=0, column=0, sticky="nsew", padx=(0, 10))
        history_header = tk.Frame(history, bg="white")
        history_header.pack(fill="x", pady=(0, 9))
        self.label(history_header, "Harcama geçmişi", 14, bold=True).pack(side="left")
        self.delete = ttk.Button(history_header, text="Seçileni sil", style="Delete.TButton", command=self.delete_record)
        self.delete.pack(side="right")

        table = tk.Frame(history, bg="white")
        table.pack(fill="both", expand=True)
        self.tree = ttk.Treeview(table, columns=("description", "category", "amount"),
                                 show="headings", selectmode="browse")
        for key, title, width in (("description", "Açıklama", 190), ("category", "Kategori", 110), ("amount", "Tutar", 105)):
            self.tree.heading(key, text=title, anchor="e" if key == "amount" else "w")
            self.tree.column(key, width=width, minwidth=70, anchor="e" if key == "amount" else "w")
        scrollbar = ttk.Scrollbar(table, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side="right", fill="y")
        self.tree.pack(fill="both", expand=True)
        self.tree.tag_configure("alternate", background="#F0F6F6")
        self.tree.bind("<<TreeviewSelect>>", self.sync_delete)
        self.tree.bind("<Delete>", self.delete_record)
        self.empty = self.label(table, "Henüz harcama yok.", color=MUTED)

        chart = self.card(panels)
        chart.grid(row=0, column=1, sticky="nsew")
        self.label(chart, "Kategori dağılımı", 14, bold=True).pack(fill="x", pady=(4, 12))
        self.canvas = tk.Canvas(chart, background="white", highlightthickness=0, width=1)
        scroll = ttk.Scrollbar(chart, orient="vertical", command=self.canvas.yview)
        self.canvas.configure(yscrollcommand=scroll.set)
        scroll.pack(side="right", fill="y")
        self.canvas.pack(side="left", fill="both", expand=True)
        self.chart_rows = tk.Frame(self.canvas, bg="white")
        window = self.canvas.create_window((0, 0), window=self.chart_rows, anchor="nw")
        self.canvas.bind("<Configure>", lambda event: self.canvas.itemconfigure(window, width=event.width))
        self.chart_rows.bind("<Configure>", lambda _: self.canvas.configure(scrollregion=self.canvas.bbox("all")))
        self.root.bind("<MouseWheel>", self.scroll_chart, add=True)

    def scroll_chart(self, event):
        x, y = self.canvas.winfo_rootx(), self.canvas.winfo_rooty()
        if x <= event.x_root < x + self.canvas.winfo_width() and y <= event.y_root < y + self.canvas.winfo_height():
            self.canvas.yview_scroll(-1 if event.delta > 0 else 1, "units")

    def sync_delete(self, _event=None):
        self.delete.state(["!disabled"] if self.tree.selection() else ["disabled"])

    def notify(self, message, error=False):
        self.status.configure(text=message, fg="#9B2940" if error else MUTED)

    def refresh(self):
        groups = summarize(self.records)
        total = sum((value for _, value in groups), Decimal(0))
        for label, value in zip(self.metrics, (money(total), len(self.records), len(groups))):
            label.configure(text=value)

        self.tree.delete(*self.tree.get_children())
        for stripe, index in enumerate(range(len(self.records) - 1, -1, -1)):
            row = self.records[index]
            self.tree.insert("", "end", iid=str(index), tags=("alternate",) if stripe % 2 else (),
                             values=(row["aciklama"], category_name(row["kategori"]), money(row["tutar"])))
        if self.records:
            self.empty.place_forget()
        else:
            self.empty.place(relx=0.5, rely=0.5, anchor="center")
        self.sync_delete()

        choices = {category_key(name): name for name in CATEGORIES}
        choices.update((category_key(name), name) for name, _ in groups)
        self.category.configure(values=tuple(choices.values()))
        for widget in self.chart_rows.winfo_children():
            widget.destroy()
        if not groups:
            self.label(self.chart_rows, "Henüz kategori toplamı yok.", color=MUTED, wraplength=190).pack(fill="x")
        for category, value in groups:
            row = tk.Frame(self.chart_rows, bg="white")
            row.pack(fill="x", pady=(0, 12))
            self.label(row, money(value), bold=True).pack(side="right")
            self.label(row, category, wraplength=105).pack(side="left", fill="x", expand=True)
            ttk.Progressbar(self.chart_rows, value=float(value / total * 100)).pack(fill="x", pady=(0, 11))
        self.canvas.yview_moveto(0)

    def commit(self, records):
        try:
            save_records(self.path, records)
        except OSError as error:
            self.notify(f"Kayıt yapılamadı. {error}", error=True)
            return False
        self.records = records
        self.refresh()
        return True

    def add_record(self, _event=None):
        description, category = self.description.get().strip(), self.category.get().strip()
        if not description or not category:
            self.notify("Açıklama ve kategori gir.", error=True)
            return
        try:
            value = parse_amount(self.cost.get())
        except ValueError as error:
            self.notify(str(error), error=True)
            return
        record = dict(aciklama=description, kategori=category, tutar=value)
        if self.commit([*self.records, record]):
            self.description.delete(0, "end")
            self.cost.delete(0, "end")
            self.description.focus_set()
            self.notify("Harcama eklendi.")

    def delete_record(self, _event=None):
        selected = self.tree.selection()
        if not selected:
            return
        index = int(selected[0])
        if messagebox.askyesno("Harcamayı sil", f"“{self.records[index]['aciklama']}” silinsin mi?",
                               default=messagebox.NO, parent=self.root):
            if self.commit(self.records[:index] + self.records[index + 1:]):
                self.notify("Harcama silindi.")

    def import_records(self):
        path = filedialog.askopenfilename(parent=self.root, filetypes=[("Harcama kayıtları", "*.json")])
        if not path:
            return
        try:
            records = read_records(Path(path))
        except (OSError, ValueError) as error:
            self.notify(f"Dosya okunamadı. {error}", error=True)
            return
        if not records:
            self.notify("Dosyada harcama kaydı yok.")
            return
        if messagebox.askyesno("JSON içe aktar", f"{len(records)} kayıt mevcut listeye eklensin mi?",
                               default=messagebox.NO, parent=self.root):
            if self.commit(self.records + records):
                self.notify(f"{len(records)} kayıt içe aktarıldı.")


def main():
    root = tk.Tk()
    root.withdraw()
    try:
        DATA.parent.mkdir(parents=True, exist_ok=True)
        with (DATA.parent / "uygulama.lock").open("a+b") as lock:
            if os.name == "nt":
                import msvcrt

                try:
                    lock.seek(0)
                    msvcrt.locking(lock.fileno(), msvcrt.LK_NBLCK, 1)
                except OSError:
                    messagebox.showinfo("Harcama Takipçisi", "Harcama Takipçisi zaten açık.", parent=root)
                    return
            try:
                records = read_records(DATA)
            except FileNotFoundError:
                records = []
            App(root, records)
            root.deiconify()
            root.mainloop()
    except (OSError, ValueError, tk.TclError) as error:
        messagebox.showerror("Harcama Takipçisi", f"Uygulama açılamadı.\n{error}", parent=root)
    finally:
        try:
            root.destroy()
        except tk.TclError:
            pass


if __name__ == "__main__":
    main()
