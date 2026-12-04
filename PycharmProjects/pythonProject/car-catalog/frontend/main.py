# frontend/main.py
import customtkinter as ctk
import tkinter as tk
from tkinter import ttk, messagebox
import re
import requests
from api_client import CarCatalogAPI
import os
from PIL import Image

# === ЦВЕТОВАЯ ПАЛИТРА ===
COLOR_PRIMARY = "#1e3a5f"  # Тёмно-синий (основные кнопки)
COLOR_SUCCESS = "#2d7d46"  # Зелёный (добавление/успех)
COLOR_DANGER = "#b91c1c"  # Красный (удаление)
COLOR_WARNING = "#d97706"  # Оранжевый (экспорт/статус)
COLOR_INFO = "#0369a1"  # Синий (редактирование)
COLOR_BG_SIDEBAR = "#f5f5f5"  # Светло-серый сайдбар
COLOR_BG_MAIN = "#ffffff"  # Белый основной фон
COLOR_BG_FORM = "#fafafa"  # Почти белый для форм
COLOR_TEXT = "#1a1a1a"  # Почти чёрный текст
COLOR_BORDER = "#d1d5db"  # Серые границы

ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")


class CarCatalogApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Каталог Автомобильного Салона")
        self.geometry("1200x720")
        self.minsize(1000, 600)
        self.lang = "ru"

        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # === БОКОВАЯ ПАНЕЛЬ ===
        self.sidebar = ctk.CTkFrame(self, width=240, corner_radius=0,
                                    fg_color=COLOR_BG_SIDEBAR,
                                    border_width=1, border_color=COLOR_BORDER)
        self.sidebar.grid(row=0, column=0, sticky="nsew")
        self.sidebar.grid_rowconfigure(6, weight=1)

        # Логотип с изображением
        logo_frame = ctk.CTkFrame(self.sidebar, fg_color=COLOR_BG_SIDEBAR)
        logo_frame.grid(row=0, column=0, padx=20, pady=20, sticky="ew")

        # Загружаем логотип
        import os
        logo_path = os.path.join(os.path.dirname(__file__), "assets", "logo.png")

        if os.path.exists(logo_path):
            self.logo_image = ctk.CTkImage(light_image=Image.open(logo_path),
                                           dark_image=Image.open(logo_path),
                                           size=(150, 100))
            logo_img_label = ctk.CTkLabel(logo_frame, image=self.logo_image, text="")
            logo_img_label.pack(pady=(10, 5))

        self.logo_label = ctk.CTkLabel(logo_frame, text="АВТОСАЛОН",
                                       font=ctk.CTkFont(size=18, weight="bold"),
                                       text_color=COLOR_PRIMARY)
        self.logo_label.pack(pady=(0, 5))

        logo_sub = ctk.CTkLabel(logo_frame, text="CAR DEALERSHIP CATALOG",
                                font=ctk.CTkFont(size=9),
                                text_color="#6b7280")
        logo_sub.pack(pady=(0, 10))

        # Разделитель
        ctk.CTkFrame(self.sidebar, height=1, fg_color=COLOR_BORDER).grid(
            row=1, column=0, padx=20, sticky="ew")

        # Кнопки меню
        self.btn_catalog = ctk.CTkButton(self.sidebar, text="Каталог",
                                         command=self.show_catalog,
                                         fg_color=COLOR_PRIMARY,
                                         hover_color="#2d4a6f",
                                         font=ctk.CTkFont(size=14),
                                         height=40)
        self.btn_catalog.grid(row=2, column=0, padx=20, pady=8, sticky="ew")

        self.btn_add = ctk.CTkButton(self.sidebar, text="Добавить автомобиль",
                                     fg_color=COLOR_SUCCESS,
                                     hover_color="#3d8d56",
                                     command=self.show_add_form,
                                     font=ctk.CTkFont(size=14),
                                     height=40)
        self.btn_add.grid(row=3, column=0, padx=20, pady=8, sticky="ew")

        self.btn_refresh = ctk.CTkButton(self.sidebar, text="Обновить",
                                         command=self.load_vehicles,
                                         fg_color=COLOR_PRIMARY,
                                         hover_color="#2d4a6f",
                                         font=ctk.CTkFont(size=14),
                                         height=40)
        self.btn_refresh.grid(row=4, column=0, padx=20, pady=8, sticky="ew")

        self.btn_export = ctk.CTkButton(self.sidebar, text="Экспорт каталога",
                                        fg_color=COLOR_WARNING,
                                        hover_color="#e98816",
                                        command=self.show_export_menu,
                                        font=ctk.CTkFont(size=14),
                                        height=40)
        self.btn_export.grid(row=5, column=0, padx=20, pady=8, sticky="ew")

        # Переключатель языка
        lang_frame = ctk.CTkFrame(self.sidebar, fg_color=COLOR_BG_SIDEBAR)
        lang_frame.grid(row=7, column=0, padx=20, pady=10, sticky="ew")

        ctk.CTkLabel(lang_frame, text="Язык:", font=ctk.CTkFont(size=12),
                     text_color=COLOR_TEXT).pack(side="left", padx=5)

        self.lang_var = tk.StringVar(value="ru")
        self.lang_menu = ctk.CTkOptionMenu(lang_frame, values=["ru", "en"],
                                           variable=self.lang_var,
                                           command=self.change_language,
                                           width=100,
                                           fg_color=COLOR_PRIMARY)
        self.lang_menu.pack(side="right", padx=5)

        # === ОСНОВНАЯ ЧАСТЬ ===
        self.main_frame = ctk.CTkFrame(self, corner_radius=0, fg_color=COLOR_BG_MAIN)
        self.main_frame.grid(row=0, column=1, sticky="nsew")

        # === СТАТУС-БАР (перенесён сюда!) ===
        self.status_bar = ctk.CTkFrame(self, height=30, fg_color=COLOR_BG_SIDEBAR,
                                       border_width=1, border_color=COLOR_BORDER)
        self.status_bar.grid(row=1, column=0, columnspan=2, sticky="ew")

        self.status_label = ctk.CTkLabel(self.status_bar, text="Готово",
                                         font=ctk.CTkFont(size=11),
                                         text_color="#4b5563")
        self.status_label.pack(side="left", padx=10)

        # Теперь создаём представления
        self.catalog_view = CatalogView(
            self.main_frame,
            lang=self.lang,
            on_edit=self.edit_vehicle,
            on_delete=self.delete_vehicle,
            on_discount=self.show_discount_calculator,
            on_toggle_status=self.toggle_status
        )
        self.add_form_view = AddFormView(self.main_frame, on_success=self.load_vehicles, lang=self.lang)

        self.show_catalog()
        self.load_vehicles()

    def show_catalog(self):
        self.add_form_view.grid_forget()
        self.catalog_view.grid(row=0, column=0, sticky="nsew", padx=0, pady=0)
        self.status_label.configure(text="Раздел: Каталог")

    def show_add_form(self):
        self.catalog_view.grid_forget()
        self.add_form_view = AddFormView(self.main_frame, on_success=self.load_vehicles, lang=self.lang)
        self.add_form_view.grid(row=0, column=0, sticky="nsew", padx=0, pady=0)
        self.status_label.configure(text="Раздел: Добавление автомобиля")

    def load_vehicles(self):
        vehicles = CarCatalogAPI.get_vehicles()
        self.catalog_view.update_table(vehicles)
        self.status_label.configure(text=f"Загружено автомобилей: {len(vehicles)}")

    def change_language(self, lang):
        self.lang = lang

        if lang == "ru":
            self.logo_label.configure(text="АВТОСАЛОН")
            self.btn_catalog.configure(text="Каталог")
            self.btn_add.configure(text="Добавить автомобиль")
            self.btn_refresh.configure(text="Обновить")
            self.btn_export.configure(text="Экспорт каталога")
            self.title("Каталог Автомобильного Салона")
        else:
            self.logo_label.configure(text="CAR DEALERSHIP")
            self.btn_catalog.configure(text="Catalog")
            self.btn_add.configure(text="Add Vehicle")
            self.btn_refresh.configure(text="Refresh")
            self.btn_export.configure(text="Export Catalog")
            self.title("Car Dealership Catalog")

        if hasattr(self, 'catalog_view'):
            self.catalog_view.update_language(lang)
            self.load_vehicles()
        if hasattr(self, 'add_form_view'):
            self.add_form_view.update_language(lang)

    def show_export_menu(self):
        export_window = ctk.CTkToplevel(self)
        export_window.title("Экспорт каталога")
        export_window.geometry("450x320")
        export_window.resizable(False, False)
        export_window.grab_set()

        ctk.CTkLabel(export_window, text="Выберите формат экспорта",
                     font=ctk.CTkFont(size=16, weight="bold"),
                     text_color=COLOR_PRIMARY).pack(pady=25)

        def export_json():
            try:
                response = requests.get("http://127.0.0.1:8000/api/vehicles/export/json")
                if response.status_code == 200:
                    messagebox.showinfo("Успех", "Каталог экспортирован в exports/catalog.json")
                else:
                    messagebox.showerror("Ошибка", "Не удалось экспортировать")
            except Exception as e:
                messagebox.showerror("Ошибка", str(e))

        def export_xml():
            try:
                response = requests.get("http://127.0.0.1:8000/api/vehicles/export/xml")
                if response.status_code == 200:
                    messagebox.showinfo("Успех", "Каталог экспортирован в exports/catalog.xml")
                else:
                    messagebox.showerror("Ошибка", "Не удалось экспортировать")
            except Exception as e:
                messagebox.showerror("Ошибка", str(e))

        def export_binary():
            try:
                response = requests.get("http://127.0.0.1:8000/api/vehicles/export/binary")
                if response.status_code == 200:
                    messagebox.showinfo("Успех", "Каталог экспортирован в exports/catalog.bin")
                else:
                    messagebox.showerror("Ошибка", "Не удалось экспортировать")
            except Exception as e:
                messagebox.showerror("Ошибка", str(e))

        btn_style = {"width": 350, "height": 45, "font": ctk.CTkFont(size=14)}
        ctk.CTkButton(export_window, text="JSON", command=export_json,
                      fg_color=COLOR_PRIMARY, **btn_style).pack(pady=8)
        ctk.CTkButton(export_window, text="XML", command=export_xml,
                      fg_color=COLOR_INFO, **btn_style).pack(pady=8)
        ctk.CTkButton(export_window, text="Binary (pickle)", command=export_binary,
                      fg_color=COLOR_WARNING, **btn_style).pack(pady=8)

    def edit_vehicle(self, vehicle_id):
        vehicles = CarCatalogAPI.get_vehicles()
        vehicle = next((v for v in vehicles if v.get("id") == vehicle_id), None)

        if vehicle:
            self.catalog_view.grid_forget()
            self.add_form_view = AddFormView(self.main_frame, on_success=self.load_vehicles,
                                             lang=self.lang, vehicle_id=vehicle_id, vehicle_data=vehicle)
            self.add_form_view.grid(row=0, column=0, sticky="nsew", padx=0, pady=0)
            self.status_label.configure(text=f"Редактирование: {vehicle.get('brand')} {vehicle.get('model')}")

    def delete_vehicle(self, vehicle_id):
        confirm_msg = "Вы уверены, что хотите удалить этот автомобиль?" if self.lang == "ru" else "Are you sure you want to delete this vehicle?"
        if messagebox.askyesno("Подтверждение" if self.lang == "ru" else "Confirmation", confirm_msg):
            result = CarCatalogAPI.delete_vehicle(vehicle_id)
            if result.get("success"):
                messagebox.showinfo("Успех" if self.lang == "ru" else "Success",
                                    "Автомобиль удалён" if self.lang == "ru" else "Vehicle deleted")
                self.load_vehicles()
            else:
                messagebox.showerror("Ошибка" if self.lang == "ru" else "Error", result.get("error"))

    def toggle_status(self, vehicle_id):
        result = CarCatalogAPI.toggle_status(vehicle_id)
        if result.get("success"):
            self.load_vehicles()
        else:
            messagebox.showerror("Ошибка" if self.lang == "ru" else "Error", result.get("error"))

    def show_discount_calculator(self, vehicle_id, vehicle_info):
        DiscountCalculator(self, vehicle_id, vehicle_info, self.lang)


class CatalogView(ctk.CTkFrame):
    def __init__(self, master, lang="ru", on_edit=None, on_delete=None,
                 on_discount=None, on_toggle_status=None):
        super().__init__(master, fg_color=COLOR_BG_MAIN)
        self.lang = lang
        self.on_edit = on_edit
        self.on_delete = on_delete
        self.on_discount = on_discount
        self.on_toggle_status = on_toggle_status

        # Заголовок
        title_frame = ctk.CTkFrame(self, fg_color=COLOR_BG_MAIN)
        title_frame.pack(fill="x", padx=30, pady=(20, 10))

        self.label = ctk.CTkLabel(title_frame,
                                  text="Список автомобилей в наличии" if lang == "ru" else "Available Vehicles",
                                  font=ctk.CTkFont(size=20, weight="bold"),
                                  text_color=COLOR_PRIMARY)
        self.label.pack(side="left")

        # Разделитель
        ctk.CTkFrame(self, height=2, fg_color=COLOR_PRIMARY).pack(fill="x", padx=30, pady=(0, 15))

        # Таблица
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("Treeview",
                        background="white",
                        foreground=COLOR_TEXT,
                        rowheight=32,
                        fieldbackground="white",
                        font=('Segoe UI', 11))
        style.configure("Treeview.Heading",
                        background=COLOR_PRIMARY,
                        foreground="white",
                        font=('Segoe UI', 11, 'bold'),
                        relief="flat")
        style.map("Treeview.Heading", background=[('active', '#2d4a6f')])
        style.map("Treeview", background=[('selected', '#c7d2fe')])

        columns = ("ID", "VIN", "Марка", "Модель", "Год", "Цена", "Тип", "Статус")
        self.tree = ttk.Treeview(self, columns=columns, show="headings", height=18)

        self.headers_ru = {"ID": "ID", "VIN": "VIN", "Марка": "Марка", "Модель": "Модель",
                           "Год": "Год", "Цена": "Цена", "Тип": "Тип", "Статус": "Статус"}
        self.headers_en = {"ID": "ID", "VIN": "VIN", "Марка": "Brand", "Модель": "Model",
                           "Год": "Year", "Цена": "Price", "Тип": "Type", "Статус": "Status"}

        widths = {"ID": 50, "VIN": 160, "Марка": 120, "Модель": 120,
                  "Год": 70, "Цена": 100, "Тип": 80, "Статус": 110}

        for col in columns:
            self.tree.heading(col, text=self.headers_ru[col] if lang == "ru" else self.headers_en[col])
            self.tree.column(col, width=widths[col], anchor="center")

        # Скроллбар
        scrollbar = ttk.Scrollbar(self, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)

        self.tree.pack(side="left", fill="both", expand=True, padx=(30, 0), pady=10)
        scrollbar.pack(side="right", fill="y", padx=(0, 30), pady=10)

        # === КНОПКИ ДЕЙСТВИЙ (в столбик) ===
        btn_frame = ctk.CTkFrame(self, fg_color=COLOR_BG_MAIN)
        btn_frame.pack(fill="x", padx=30, pady=(10, 20))

        btn_width = 220
        btn_height = 42

        self.btn_edit = ctk.CTkButton(btn_frame, text="Редактировать" if lang == "ru" else "Edit",
                                      command=self.edit_selected,
                                      fg_color=COLOR_INFO,
                                      hover_color="#0c7ab8",
                                      font=ctk.CTkFont(size=13),
                                      width=btn_width, height=btn_height)
        self.btn_edit.pack(pady=5)

        self.btn_delete = ctk.CTkButton(btn_frame, text="Удалить" if lang == "ru" else "Delete",
                                        command=self.delete_selected,
                                        fg_color=COLOR_DANGER,
                                        hover_color="#dc2626",
                                        font=ctk.CTkFont(size=13),
                                        width=btn_width, height=btn_height)
        self.btn_delete.pack(pady=5)

        self.btn_discount = ctk.CTkButton(btn_frame, text="Рассчитать скидку" if lang == "ru" else "Calculate Discount",
                                          command=self.discount_selected,
                                          fg_color=COLOR_SUCCESS,
                                          hover_color="#3d8d56",
                                          font=ctk.CTkFont(size=13),
                                          width=btn_width, height=btn_height)
        self.btn_discount.pack(pady=5)

        self.btn_status = ctk.CTkButton(btn_frame, text="Сменить статус" if lang == "ru" else "Toggle Status",
                                        command=self.toggle_status_selected,
                                        fg_color=COLOR_WARNING,
                                        hover_color="#e98816",
                                        font=ctk.CTkFont(size=13),
                                        width=btn_width, height=btn_height)
        self.btn_status.pack(pady=5)

    def get_selected_vehicle(self):
        selection = self.tree.selection()
        if not selection:
            return None
        item = self.tree.item(selection[0])
        values = item['values']
        return {
            "id": values[0],
            "vin": values[1],
            "brand": values[2],
            "model": values[3],
            "year": values[4],
            "price": float(str(values[5]).replace("$", "")),
            "type": values[6],
            "status": values[7]
        }

    def edit_selected(self):
        vehicle = self.get_selected_vehicle()
        if vehicle and self.on_edit:
            self.on_edit(vehicle["id"])
        else:
            msg = "Сначала выберите автомобиль в таблице" if self.lang == "ru" else "Please select a vehicle first"
            messagebox.showwarning("Внимание" if self.lang == "ru" else "Warning", msg)

    def delete_selected(self):
        vehicle = self.get_selected_vehicle()
        if vehicle and self.on_delete:
            self.on_delete(vehicle["id"])
        else:
            msg = "Сначала выберите автомобиль в таблице" if self.lang == "ru" else "Please select a vehicle first"
            messagebox.showwarning("Внимание" if self.lang == "ru" else "Warning", msg)

    def discount_selected(self):
        vehicle = self.get_selected_vehicle()
        if vehicle and self.on_discount:
            self.on_discount(vehicle["id"], vehicle)
        else:
            msg = "Сначала выберите автомобиль в таблице" if self.lang == "ru" else "Please select a vehicle first"
            messagebox.showwarning("Внимание" if self.lang == "ru" else "Warning", msg)

    def toggle_status_selected(self):
        vehicle = self.get_selected_vehicle()
        if vehicle and self.on_toggle_status:
            self.on_toggle_status(vehicle["id"])
        else:
            msg = "Сначала выберите автомобиль в таблице" if self.lang == "ru" else "Please select a vehicle first"
            messagebox.showwarning("Внимание" if self.lang == "ru" else "Warning", msg)

    def update_table(self, vehicles):
        for row in self.tree.get_children():
            self.tree.delete(row)

        for i, v in enumerate(vehicles):
            status = "В наличии" if v.get("is_available") else "Продано"
            if self.lang == "en":
                status = "Available" if v.get("is_available") else "Sold"

            tags = ("evenrow",) if i % 2 == 0 else ("oddrow",)

            self.tree.insert("", "end", values=(
                v.get("id"), v.get("vin"), v.get("brand"), v.get("model"),
                v.get("year"), f"${v.get('price')}", v.get("type"), status
            ), tags=tags)

        # Настройка чередования цветов
        self.tree.tag_configure("evenrow", background="#ffffff")
        self.tree.tag_configure("oddrow", background="#f9fafb")

    def update_language(self, lang):
        self.lang = lang
        headers = self.headers_ru if lang == "ru" else self.headers_en

        if lang == "ru":
            self.label.configure(text="Список автомобилей в наличии")
            self.btn_edit.configure(text="Редактировать")
            self.btn_delete.configure(text="Удалить")
            self.btn_discount.configure(text="Рассчитать скидку")
            self.btn_status.configure(text="Сменить статус")
        else:
            self.label.configure(text="Available Vehicles")
            self.btn_edit.configure(text="Edit")
            self.btn_delete.configure(text="Delete")
            self.btn_discount.configure(text="Calculate Discount")
            self.btn_status.configure(text="Toggle Status")

        for col in self.tree["columns"]:
            self.tree.heading(col, text=headers[col])


class AddFormView(ctk.CTkFrame):
    def __init__(self, master, on_success, lang="ru", vehicle_id=None, vehicle_data=None):
        super().__init__(master, fg_color=COLOR_BG_MAIN)
        self.on_success = on_success
        self.lang = lang
        self.vehicle_id = vehicle_id

        title = "Добавление нового автомобиля" if lang == "ru" else "Add New Vehicle"
        if vehicle_id:
            title = "Редактирование автомобиля" if lang == "ru" else "Edit Vehicle"

        # Заголовок
        title_frame = ctk.CTkFrame(self, fg_color=COLOR_BG_MAIN)
        title_frame.pack(fill="x", padx=30, pady=(20, 10))

        self.label = ctk.CTkLabel(title_frame, text=title,
                                  font=ctk.CTkFont(size=20, weight="bold"),
                                  text_color=COLOR_PRIMARY)
        self.label.pack(side="left")

        ctk.CTkFrame(self, height=2, fg_color=COLOR_PRIMARY).pack(fill="x", padx=30, pady=(0, 20))

        # Форма
        form_frame = ctk.CTkFrame(self, fg_color=COLOR_BG_FORM,
                                  border_width=1, border_color=COLOR_BORDER,
                                  corner_radius=8)
        form_frame.pack(pady=10, padx=50, fill="x")

        self.vin_var = tk.StringVar(value=vehicle_data.get("vin", "") if vehicle_data else "")
        self.brand_var = tk.StringVar(value=vehicle_data.get("brand", "") if vehicle_data else "")
        self.model_var = tk.StringVar(value=vehicle_data.get("model", "") if vehicle_data else "")
        self.year_var = tk.StringVar(value=str(vehicle_data.get("year", "")) if vehicle_data else "")
        self.price_var = tk.StringVar(value=str(vehicle_data.get("price", "")) if vehicle_data else "")
        self.color_var = tk.StringVar(value=vehicle_data.get("color", "") if vehicle_data else "")
        self.type_var = tk.StringVar(value=vehicle_data.get("type", "sedan") if vehicle_data else "sedan")

        self.labels_ru = {
            "vin": "VIN-код (17 символов):",
            "brand": "Марка:",
            "model": "Модель:",
            "year": "Год выпуска:",
            "price": "Цена ($):",
            "color": "Цвет:",
            "type": "Тип кузова:"
        }
        self.labels_en = {
            "vin": "VIN Code (17 characters):",
            "brand": "Brand:",
            "model": "Model:",
            "year": "Year:",
            "price": "Price ($):",
            "color": "Color:",
            "type": "Body Type:"
        }

        fields = [
            ("vin", self.vin_var),
            ("brand", self.brand_var),
            ("model", self.model_var),
            ("year", self.year_var),
            ("price", self.price_var),
            ("color", self.color_var),
        ]

        self.label_widgets = {}
        self.entry_widgets = {}

        for i, (key, var) in enumerate(fields):
            label = ctk.CTkLabel(form_frame,
                                 text=self.labels_ru[key] if lang == "ru" else self.labels_en[key],
                                 anchor="w",
                                 font=ctk.CTkFont(size=13),
                                 text_color=COLOR_TEXT)
            label.grid(row=i, column=0, padx=20, pady=12, sticky="w")
            self.label_widgets[key] = label

            entry = ctk.CTkEntry(form_frame, textvariable=var, width=320,
                                 font=ctk.CTkFont(size=13),
                                 border_width=1, border_color=COLOR_BORDER)
            entry.grid(row=i, column=1, padx=(0, 20), pady=12)
            self.entry_widgets[key] = entry

        type_label = ctk.CTkLabel(form_frame,
                                  text=self.labels_ru["type"] if lang == "ru" else self.labels_en["type"],
                                  anchor="w",
                                  font=ctk.CTkFont(size=13),
                                  text_color=COLOR_TEXT)
        type_label.grid(row=7, column=0, padx=20, pady=12, sticky="w")
        self.label_widgets["type"] = type_label

        self.type_menu = ctk.CTkOptionMenu(form_frame,
                                           values=["sedan", "suv", "truck"],
                                           variable=self.type_var,
                                           width=320,
                                           fg_color=COLOR_PRIMARY,
                                           font=ctk.CTkFont(size=13))
        self.type_menu.grid(row=7, column=1, padx=(0, 20), pady=12)

        # Кнопка сохранения
        btn_frame = ctk.CTkFrame(self, fg_color=COLOR_BG_MAIN)
        btn_frame.pack(pady=20)

        btn_text = "Сохранить изменения" if vehicle_id else ("Сохранить" if lang == "ru" else "Save")
        self.btn_save = ctk.CTkButton(btn_frame, text=btn_text,
                                      fg_color=COLOR_SUCCESS,
                                      hover_color="#3d8d56",
                                      font=ctk.CTkFont(size=14, weight="bold"),
                                      width=250, height=45,
                                      command=self.save_vehicle)
        self.btn_save.pack()

    def save_vehicle(self):
        vin = self.vin_var.get().strip().upper()
        vin_pattern = r'^[A-HJ-NPR-Z0-9]{17}$'

        if not re.match(vin_pattern, vin):
            error_msg = "Некорректный VIN-код!\nОн должен содержать ровно 17 символов (латиница и цифры, без I, O, Q)."
            if self.lang == "en":
                error_msg = "Invalid VIN code!\nIt must contain exactly 17 characters (letters and numbers, without I, O, Q)."
            messagebox.showerror("Ошибка" if self.lang == "ru" else "Error", error_msg)
            return

        try:
            year = int(self.year_var.get())
            price = float(self.price_var.get())
        except ValueError:
            error_msg = "Год и Цена должны быть числами!"
            if self.lang == "en":
                error_msg = "Year and Price must be numbers!"
            messagebox.showerror("Ошибка" if self.lang == "ru" else "Error", error_msg)
            return

        vehicle_data = {
            "vin": vin,
            "brand": self.brand_var.get().strip(),
            "model": self.model_var.get().strip(),
            "year": year,
            "price": price,
            "color": self.color_var.get().strip(),
            "type": self.type_var.get()
        }

        if self.vehicle_id:
            result = CarCatalogAPI.update_vehicle(self.vehicle_id, vehicle_data)
            success_msg = "Автомобиль обновлён!" if self.lang == "ru" else "Vehicle updated!"
        else:
            result = CarCatalogAPI.add_vehicle(vehicle_data)
            if result.get("success"):
                success_msg = f"Автомобиль {result['data']['brand']} {result['data']['model']} успешно добавлен!"
                if self.lang == "en":
                    success_msg = f"Vehicle {result['data']['brand']} {result['data']['model']} successfully added!"
            else:
                success_msg = ""

        if result.get("success"):
            messagebox.showinfo("Успех" if self.lang == "ru" else "Success", success_msg)
            for var in [self.vin_var, self.brand_var, self.model_var, self.year_var, self.price_var, self.color_var]:
                var.set("")
            self.on_success()
        else:
            messagebox.showerror("Ошибка" if self.lang == "ru" else "Error", result.get("error", "Неизвестная ошибка"))

    def update_language(self, lang):
        self.lang = lang
        labels = self.labels_ru if lang == "ru" else self.labels_en

        title = "Добавление нового автомобиля" if lang == "ru" else "Add New Vehicle"
        if self.vehicle_id:
            title = "Редактирование автомобиля" if lang == "ru" else "Edit Vehicle"

        self.label.configure(text=title)
        self.btn_save.configure(
            text="Сохранить изменения" if self.vehicle_id else ("Сохранить" if lang == "ru" else "Save"))

        for key, widget in self.label_widgets.items():
            widget.configure(text=labels[key])


class DiscountCalculator(ctk.CTkToplevel):
    """Калькулятор скидки (Паттерн Strategy - Пункт 2)"""

    def __init__(self, parent, vehicle_id, vehicle_info, lang="ru"):
        super().__init__(parent)
        self.title("Калькулятор скидки" if lang == "ru" else "Discount Calculator")
        self.geometry("500x450")
        self.resizable(False, False)
        self.lang = lang
        self.vehicle_id = vehicle_id
        self.grab_set()

        # Заголовок
        ctk.CTkLabel(self, text=f"{vehicle_info['brand']} {vehicle_info['model']}",
                     font=ctk.CTkFont(size=22, weight="bold"),
                     text_color=COLOR_PRIMARY).pack(pady=25)

        ctk.CTkLabel(self, text=f"Исходная цена: ${vehicle_info['price']:.2f}",
                     font=ctk.CTkFont(size=15),
                     text_color=COLOR_TEXT).pack(pady=5)

        ctk.CTkFrame(self, height=1, fg_color=COLOR_BORDER).pack(fill="x", padx=30, pady=20)

        ctk.CTkLabel(self, text="Выберите тип скидки:",
                     font=ctk.CTkFont(size=14, weight="bold"),
                     text_color=COLOR_TEXT).pack(pady=10)

        self.discount_type = tk.StringVar(value="cash")

        discounts_ru = [("Наличные (5% для седанов)", "cash"),
                        ("Кредит (3% для внедорожников)", "credit"),
                        ("Trade-in (7% для грузовиков)", "trade_in")]
        discounts_en = [("Cash (5% for sedans)", "cash"),
                        ("Credit (3% for SUVs)", "credit"),
                        ("Trade-in (7% for trucks)", "trade_in")]

        discounts = discounts_ru if lang == "ru" else discounts_en

        for text, value in discounts:
            ctk.CTkRadioButton(self, text=text, variable=self.discount_type, value=value,
                               font=ctk.CTkFont(size=13)).pack(pady=6, padx=40, anchor="w")

        self.btn_calculate = ctk.CTkButton(self, text="Рассчитать" if lang == "ru" else "Calculate",
                                           command=self.calculate,
                                           fg_color=COLOR_PRIMARY,
                                           hover_color="#2d4a6f",
                                           font=ctk.CTkFont(size=14, weight="bold"),
                                           width=200, height=42)
        self.btn_calculate.pack(pady=25)

        self.result_label = ctk.CTkLabel(self, text="",
                                         font=ctk.CTkFont(size=15, weight="bold"),
                                         text_color=COLOR_SUCCESS)
        self.result_label.pack(pady=10)

    def calculate(self):
        discount_type = self.discount_type.get()
        result = CarCatalogAPI.calculate_discount(self.vehicle_id, discount_type)

        if result.get("success"):
            data = result["data"]
            if self.lang == "ru":
                text = f"Скидка: ${data['discount_amount']:.2f} ({data['discount_percent']}%)\nИтоговая цена: ${data['final_price']:.2f}"
            else:
                text = f"Discount: ${data['discount_amount']:.2f} ({data['discount_percent']}%)\nFinal price: ${data['final_price']:.2f}"
            self.result_label.configure(text=text, text_color=COLOR_SUCCESS)
        else:
            self.result_label.configure(text="Ошибка расчёта" if self.lang == "ru" else "Calculation error",
                                        text_color=COLOR_DANGER)


if __name__ == "__main__":
    app = CarCatalogApp()
    app.mainloop()