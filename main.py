import tkinter as tk
from tkinter import messagebox
import ttkbootstrap as ttk
from ttkbootstrap.constants import *

# -----------------------------------------------------------------------------
# BASE DE DATOS DE REFERENCIA (Precios sugeridos)
# -----------------------------------------------------------------------------

THICKNESS_MAP = {
    "1/8": 0.03, "3/16": 0.05, "1/4": 0.07, "5/16": 0.08,
    "3/8": 0.10, "1/2": 0.14, "5/8": 0.17, "3/4": 0.21,
    "1": 0.28, "1 1/4": 0.35, "1 1/2": 0.42, "2": 0.63,
    "3": 0.85, "3 1/2": 0.99, "4": 1.13,
}

MATERIALS_DB = {
    "Acero HR (A36)": 600,
    "Acero Inoxidable (304)": 1850,
    "Acero Inoxidable (316)": 2400,
    "Aluminio (6061)": 850,
    "Bronce": 3200,
    "Nylamid (Plástico Ing.)": 450
}

class PlateQuoterApp(ttk.Window):
    def __init__(self):
        super().__init__(themename="flatly")
        self.title("Cotizador Mecánica Precisión - Edición Flexible")
        self.geometry("600x780") 
        self.resizable(False, False)

        # --- Variables de Estado ---
        first_material = list(MATERIALS_DB.keys())[0]
        
        self.material_var = tk.StringVar(value=first_material)
        self.price_factor_var = tk.DoubleVar(value=MATERIALS_DB[first_material])
        
        self.thickness_var = tk.StringVar(value="1/4")
        self.length_var = tk.DoubleVar(value=20.0)
        self.width_var = tk.DoubleVar(value=20.0)
        self.quantity_var = tk.IntVar(value=1)
        
        self.labor_hours_var = tk.DoubleVar(value=0.0)
        self.hourly_rate_var = tk.DoubleVar(value=15000.0)

        self._create_ui()

    def _create_ui(self):
        main_frame = ttk.Frame(self, padding=20)
        main_frame.pack(fill=BOTH, expand=YES)

        # Header
        lbl_title = ttk.Label(main_frame, text="Cotizador Industrial Pro", font=("Segoe UI", 20, "bold"))
        lbl_title.pack(pady=(0, 20))

        # --- SECCIÓN 1: MATERIAL Y PRECIO ---
        # CORRECCIÓN: Se eliminó 'padding=10'
        step1_frame = ttk.LabelFrame(main_frame, text=" 1. Material y Costos ")
        step1_frame.pack(fill=X, pady=(0, 15))

        # Contenedor interno para dar margen (ya que quitamos padding del frame)
        inner_s1 = ttk.Frame(step1_frame, padding=10)
        inner_s1.pack(fill=X)

        ttk.Label(inner_s1, text="Tipo de Material:").pack(anchor=W)
        self.cbo_material = ttk.Combobox(
            inner_s1,
            textvariable=self.material_var,
            values=list(MATERIALS_DB.keys()),
            state="readonly",
            bootstyle="info"
        )
        self.cbo_material.pack(fill=X, pady=(5, 10))
        
        self.cbo_material.bind("<<ComboboxSelected>>", self._on_material_change)

        row_mat_details = ttk.Frame(inner_s1)
        row_mat_details.pack(fill=X)

        col_price = ttk.Frame(row_mat_details)
        col_price.pack(side=LEFT, fill=X, expand=YES, padx=(0, 5))
        
        ttk.Label(col_price, text="Factor Precio (Editable):", bootstyle="danger").pack(anchor=W)
        ttk.Entry(col_price, textvariable=self.price_factor_var).pack(fill=X, pady=5)

        col_thick = ttk.Frame(row_mat_details)
        col_thick.pack(side=LEFT, fill=X, expand=YES, padx=(5, 0))
        
        ttk.Label(col_thick, text="Grosor (pulgadas):").pack(anchor=W)
        cbo_thickness = ttk.Combobox(
            col_thick, 
            textvariable=self.thickness_var, 
            values=list(THICKNESS_MAP.keys()),
            state="readonly"
        )
        cbo_thickness.pack(fill=X, pady=5)

        # --- SECCIÓN 2: DIMENSIONES ---
        # CORRECCIÓN: Se eliminó 'padding=10'
        step2_frame = ttk.LabelFrame(main_frame, text=" 2. Dimensiones ")
        step2_frame.pack(fill=X, pady=(0, 15))

        inner_s2 = ttk.Frame(step2_frame, padding=10)
        inner_s2.pack(fill=X)

        row_dims = ttk.Frame(inner_s2)
        row_dims.pack(fill=X)

        col_l = ttk.Frame(row_dims)
        col_l.pack(side=LEFT, fill=X, expand=YES, padx=(0, 5))
        ttk.Label(col_l, text="Largo (cm):").pack(anchor=W)
        ttk.Entry(col_l, textvariable=self.length_var).pack(fill=X)

        col_w = ttk.Frame(row_dims)
        col_w.pack(side=LEFT, fill=X, expand=YES, padx=(5, 0))
        ttk.Label(col_w, text="Ancho (cm):").pack(anchor=W)
        ttk.Entry(col_w, textvariable=self.width_var).pack(fill=X)

        ttk.Label(inner_s2, text="Cantidad de Piezas:").pack(anchor=W, pady=(10,0))
        ttk.Entry(inner_s2, textvariable=self.quantity_var).pack(fill=X, pady=(5,0))

        # --- SECCIÓN 3: MAQUINADO ---
        # CORRECCIÓN: Se eliminó 'padding=10'
        step3_frame = ttk.LabelFrame(main_frame, text=" 3. Maquinado / CNC ")
        step3_frame.pack(fill=X, pady=(0, 20))

        inner_s3 = ttk.Frame(step3_frame, padding=10)
        inner_s3.pack(fill=X)

        row_labor = ttk.Frame(inner_s3)
        row_labor.pack(fill=X)

        col_h = ttk.Frame(row_labor)
        col_h.pack(side=LEFT, fill=X, expand=YES, padx=(0, 5))
        ttk.Label(col_h, text="Horas Trabajo:").pack(anchor=W)
        ttk.Entry(col_h, textvariable=self.labor_hours_var).pack(fill=X)

        col_r = ttk.Frame(row_labor)
        col_r.pack(side=LEFT, fill=X, expand=YES, padx=(5, 0))
        ttk.Label(col_r, text="Tarifa Hora (₡):").pack(anchor=W)
        ttk.Entry(col_r, textvariable=self.hourly_rate_var).pack(fill=X)

        # Botón Calcular
        btn_calc = ttk.Button(main_frame, text="CALCULAR COTIZACIÓN", command=self.calculate, bootstyle="primary")
        btn_calc.pack(fill=X, pady=(0, 15), ipady=5)

        # Resultados
        self.result_frame = ttk.LabelFrame(main_frame, text=" Resultados ")
        
        self.lbl_material_cost = ttk.Label(self.result_frame, text="Costo Material: --", font=("Segoe UI", 9))
        self.lbl_material_cost.pack(anchor=W, padx=15, pady=(10, 2))

        self.lbl_labor_cost = ttk.Label(self.result_frame, text="Costo Maquinado: --", font=("Segoe UI", 9))
        self.lbl_labor_cost.pack(anchor=W, padx=15, pady=2)

        ttk.Separator(self.result_frame, orient=HORIZONTAL).pack(fill=X, padx=15, pady=5)

        self.lbl_total_price = ttk.Label(self.result_frame, text="TOTAL: --", font=("Segoe UI", 16, "bold"), bootstyle="success")
        self.lbl_total_price.pack(anchor=W, padx=15, pady=(5, 15))

    def _on_material_change(self, event):
        selected_material = self.material_var.get()
        suggested_price = MATERIALS_DB.get(selected_material, 0)
        self.price_factor_var.set(suggested_price)

    def cm_to_inches(self, cm):
        return cm / 2.54

    def calculate(self):
        try:
            l_cm = float(self.length_var.get())
            w_cm = float(self.width_var.get())
            qty = int(self.quantity_var.get())
            hours = float(self.labor_hours_var.get())
            rate = float(self.hourly_rate_var.get())
            material_price_factor = float(self.price_factor_var.get())

            if l_cm <= 0 or w_cm <= 0 or qty <= 0:
                messagebox.showwarning("Error", "Dimensiones deben ser > 0")
                return

            mat_name = self.material_var.get()
            t_key = self.thickness_var.get()
            
            thick_factor = THICKNESS_MAP[t_key]
            area_in = self.cm_to_inches(l_cm) * self.cm_to_inches(w_cm)
            
            unit_material_cost = thick_factor * area_in * material_price_factor
            total_material_cost = unit_material_cost * qty

            total_labor_cost = hours * rate
            grand_total = total_material_cost + total_labor_cost

            self.lbl_material_cost.config(text=f"Material ({mat_name} @ {material_price_factor}): ₡ {total_material_cost:,.2f}")
            self.lbl_labor_cost.config(text=f"Maquinado ({hours}h): ₡ {total_labor_cost:,.2f}")
            self.lbl_total_price.config(text=f"TOTAL NETO: ₡ {grand_total:,.2f}")

            self.result_frame.pack(fill=X, expand=YES)

        except ValueError:
            messagebox.showerror("Error de Datos", "Por favor revise que todos los campos contengan números válidos.")
        except Exception as e:
            messagebox.showerror("Error Crítico", str(e))

if __name__ == "__main__":
    app = PlateQuoterApp()
    app.mainloop()