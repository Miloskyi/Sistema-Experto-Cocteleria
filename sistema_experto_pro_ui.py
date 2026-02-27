import clips
import tkinter as tk
from tkinter import ttk, messagebox
import sys

# ==========================
# CONFIGURAR ESTILO
# ==========================

def configurar_estilo():
    style = ttk.Style()
    style.theme_use("clam")

    style.configure("TFrame", background="#1e1e2f")
    style.configure("TLabel", background="#1e1e2f",
                    foreground="white", font=("Segoe UI", 11))
    style.configure("TButton",
                    font=("Segoe UI", 10),
                    padding=6)
    style.configure("Header.TLabel",
                    font=("Segoe UI", 20, "bold"),
                    foreground="#4cc9f0")

# ==========================
# CREAR SISTEMA EXPERTO
# ==========================

def crear_sistema():
    sistema = clips.Environment()
    sistema.clear()

    reglas = [
    """
    (defrule reglaMojito
        (mojito)
     =>
        (assert (ingrediente ron))
        (assert (ingrediente hierbabuena))
        (assert (ingrediente limon))
    )
    """,
    """
    (defrule reglaMargarita
        (margarita)
     =>
        (assert (ingrediente tequila))
        (assert (ingrediente limon))
        (assert (ingrediente triple_sec))
    )
    """,
    """
    (defrule reglaCubaLibre
        (cuba_libre)
     =>
        (assert (ingrediente ron))
        (assert (ingrediente cola))
    )
    """,
    """
    (defrule reglaMartini
        (martini)
     =>
        (assert (ingrediente ginebra))
        (assert (ingrediente vermut))
    )
    """,
    """
    (defrule reglaPinaColada
        (pina_colada)
     =>
        (assert (ingrediente ron))
        (assert (ingrediente pina))
        (assert (ingrediente crema_coco))
    )
    """,
    """
    (defrule reglaTequilaSunrise
        (tequila_sunrise)
     =>
        (assert (ingrediente tequila))
        (assert (ingrediente jugo_naranja))
    )
    """
    ]

    for regla in reglas:
        sistema.build(regla)

    return sistema


sistema = crear_sistema()

# ==========================
# FUNCIONES
# ==========================

def ingresar_hecho():
    hecho = entrada.get().strip()
    if not hecho:
        messagebox.showwarning("Error", "Ingrese un hecho válido")
        return

    try:
        sistema.assert_string(f"({hecho})")
        escribir_consola(f" Hecho agregado: ({hecho})")
        entrada.delete(0, tk.END)
    except Exception as e:
        messagebox.showerror("Error", str(e))


def ver_hechos():
    escribir_consola("\n HECHOS ACTUALES")
    for fact in sistema.facts():
        escribir_consola(str(fact))


def ver_reglas():
    escribir_consola("\n REGLAS CARGADAS")
    for r in sistema.rules():
        escribir_consola(str(r))


def ver_agenda():
    escribir_consola("\n AGENDA")
    for ac in sistema.activations():
        escribir_consola(str(ac))


def ejecutar():
    escribir_consola("\n EJECUTANDO MOTOR...")
    sistema.run()
    escribir_consola("✔ Motor finalizado")


def reiniciar():
    global sistema
    sistema = crear_sistema()
    consola.delete("1.0", tk.END)
    escribir_consola(" Sistema reiniciado")


def salir():
    confirmar = messagebox.askyesno(
        "Salir", "¿Está seguro que desea cerrar el sistema?")
    if confirmar:
        ventana.quit()
        ventana.destroy()
        sys.exit()


def escribir_consola(texto):
    consola.insert(tk.END, texto + "\n")
    consola.see(tk.END)


# ==========================
# INTERFAZ
# ==========================

ventana = tk.Tk()
ventana.title("Sistema Experto de Coctelería - CLIPS")
ventana.geometry("1100x700")
ventana.configure(bg="#1e1e2f")

configurar_estilo()
ventana.protocol("WM_DELETE_WINDOW", salir)

# ----- HEADER -----
header = ttk.Label(
    ventana,
    text="🍸 Sistema Experto de Coctelería (CLIPS)",
    style="Header.TLabel"
)
header.pack(pady=20)

# ----- PANEL PRINCIPAL -----
panel = ttk.Frame(ventana)
panel.pack(fill="both", expand=True, padx=20, pady=10)

# ----- PANEL IZQUIERDO (CONTROLES) -----
panel_izq = ttk.Frame(panel)
panel_izq.pack(side="left", fill="y", padx=20)

ttk.Label(panel_izq, text="Ingrese un hecho").pack(pady=5)

entrada = ttk.Entry(panel_izq, width=35)
entrada.pack(pady=5)

ttk.Button(panel_izq, text="Agregar Hecho",
           command=ingresar_hecho).pack(fill="x", pady=5)

ttk.Separator(panel_izq).pack(fill="x", pady=15)

ttk.Button(panel_izq, text="Ver Hechos",
           command=ver_hechos).pack(fill="x", pady=3)

ttk.Button(panel_izq, text="Ver Reglas",
           command=ver_reglas).pack(fill="x", pady=3)

ttk.Button(panel_izq, text="Ver Agenda",
           command=ver_agenda).pack(fill="x", pady=3)

ttk.Button(panel_izq, text="Ejecutar Motor",
           command=ejecutar).pack(fill="x", pady=8)

ttk.Button(panel_izq, text="Reiniciar Sistema",
           command=reiniciar).pack(fill="x", pady=3)

ttk.Separator(panel_izq).pack(fill="x", pady=15)

ttk.Button(panel_izq, text="Salir",
           command=salir).pack(fill="x", pady=5)

# ----- PANEL DERECHO (CONSOLA) -----
panel_der = ttk.Frame(panel)
panel_der.pack(side="right", fill="both", expand=True)

scrollbar = ttk.Scrollbar(panel_der)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

consola = tk.Text(panel_der,
                  bg="#12121c",
                  fg="#00ffcc",
                  insertbackground="white",
                  font=("Consolas", 10),
                  yscrollcommand=scrollbar.set)

consola.pack(fill="both", expand=True)

scrollbar.config(command=consola.yview)

ventana.mainloop()