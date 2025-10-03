
import tkinter as tk
from tkinter import ttk, messagebox
import random

# ---------------------- DATOS ---------------------- #
recetas = {
    "Desayuno": {
        "Avena con Frutas y Nueces": {
            "ingredientes": [
                "1 taza de avena",
                "1 taza de leche",
                "1 cucharada de miel",
                "1/2 taza de frutas frescas (fresas, plátanos, etc.)",
                "1/4 taza de nueces picadas (nueces, almendras, etc.)",
            ],
            "instrucciones": [
                "1. Cocina la avena según las instrucciones del paquete",
                "2. Agrega la leche y la miel a la avena cocida",
                "3. Mezcla las frutas frescas y las nueces picadas",
                "4. Sirve caliente o frío",
            ],
        },
        "Huevos Revueltos con Espinacas y Queso": {
            "ingredientes": [
                "2 huevos",
                "1 taza de espinacas frescas picadas",
                "1/4 taza de queso rallado (parmesano, cheddar, etc.)",
                "Sal y pimienta al gusto",
            ],
            "instrucciones": [
                "1. Bate los huevos en un tazón y agrega sal y pimienta al gusto",
                "2. Calienta una sartén con un poco de aceite y agrega las espinacas frescas",
                "3. Cocina las espinacas hasta que estén suaves",
                "4. Agrega los huevos batidos y cocina hasta que estén revueltos",
                "5. Agrega el queso rallado y mezcla bien",
            ],
        },
        "Tostada de Aguacate y Huevo": {
            "ingredientes": [
                "2 rebanadas de pan integral",
                "1 aguacate maduro",
                "2 huevos",
                "Sal y pimienta al gusto",
            ],
            "instrucciones": [
                "1. Tuesta el pan integral",
                "2. Unta el aguacate maduro en el pan tostado",
                "3. Fríe los huevos en una sartén con un poco de aceite",
                "4. Coloca los huevos fritos sobre el aguacate",
                "5. Agrega sal y pimienta al gusto",
            ],
        },
    },
    "Almuerzo": {
        "Pollo al Curry con Arroz": {
            "ingredientes": [
                "1 pechuga de pollo",
                "1 cucharada de aceite de oliva",
                "1 cebolla picada",
                "2 dientes de ajo picados",
                "1 cucharada de curry en polvo",
                "1 taza de arroz blanco",
                "Sal y pimienta al gusto",
            ],
            "instrucciones": [
                "1. Calienta el aceite de oliva en una sartén y cocina la cebolla y el ajo hasta que estén suaves",
                "2. Agrega el pollo y cocina hasta que esté dorado",
                "3. Agrega el curry en polvo y mezcla bien",
                "4. Cocina el arroz blanco según las instrucciones del paquete",
                "5. Sirve el pollo al curry sobre el arroz blanco",
            ],
        },
        "Ensalada de Atún con Lechuga y Tomate": {
            "ingredientes": [
                "1 lata de atún en aceite",
                "2 tazas de lechuga fresca picada",
                "1 tomate picado",
                "1/4 taza de aceitunas negras picadas",
                "2 cucharadas de aceite de oliva",
                "1 cucharada de jugo de limón",
                "Sal y pimienta al gusto",
            ],
            "instrucciones": [
                "1. Mezcla la lechuga fresca, el tomate y las aceitunas negras en un tazón",
                "2. Agrega el atún en aceite y mezcla bien",
                "3. Adereza con aceite de oliva y jugo de limón",
                "4. Sirve fresco",
            ],
        },
        "Tacos de Carne con Salsa y Guacamole": {
            "ingredientes": [
                "500g de carne molida (res o cerdo)",
                "1 cebolla picada",
                "2 dientes de ajo picados",
                "1 cucharada de comino molido",
                "1 cucharada de pimentón",
                "8 tortillas de maíz",
                "Salsa y guacamole al gusto",
            ],
            "instrucciones": [
                "1. Cocina la carne molida en una sartén con un poco de aceite hasta que esté dorada",
                "2. Agrega la cebolla y el ajo picados y cocina hasta que estén suaves",
                "3. Agrega el comino molido y el pimentón y mezcla bien",
                "4. Calienta las tortillas de maíz",
                "5. Sirve la carne en las tortillas con salsa y guacamole al gusto",
            ],
        },
    },
    "Cena": {
        "Salmón al Horno con Verduras": {
            "ingredientes": [
                "4 filetes de salmón",
                "2 cucharadas de aceite de oliva",
                "1 cucharada de jugo de limón",
                "2 tazas de verduras mixtas (brócoli, zanahoria, pimiento)",
                "Sal y pimienta al gusto",
            ],
            "instrucciones": [
                "1. Precalienta el horno a 180°C",
                "2. Coloca los filetes de salmón en una bandeja para hornear",
                "3. Mezcla el aceite de oliva y el jugo de limón y unta sobre el salmón",
                "4. Coloca las verduras mixtas alrededor del salmón",
                "5. Hornea durante 12-15 minutos o hasta que el salmón esté cocido",
            ],
        },
        "Pasta con Salsa de Tomate y Albahaca": {
            "ingredientes": [
                "250g de pasta (spaghetti o fettuccine)",
                "2 tazas de salsa de tomate",
                "1/4 taza de albahaca fresca picada",
                "1/4 taza de queso parmesano rallado",
                "Sal y pimienta al gusto",
            ],
            "instrucciones": [
                "1. Cocina la pasta según las instrucciones del paquete",
                "2. Calienta la salsa de tomate en una sartén",
                "3. Agrega la albahaca fresca picada y mezcla bien",
                "4. Mezcla la pasta cocida con la salsa de tomate",
                "5. Espolvorea queso parmesano rallado sobre la pasta",
            ],
        },
        "Pollo al Grill con Puré de Papas": {
            "ingredientes": [
                "4 pechugas de pollo",
                "2 papas grandes",
                "1/4 taza de mantequilla",
                "1/2 taza de leche",
                "Sal y pimienta al gusto",
            ],
            "instrucciones": [
                "1. Precalienta el grill o una sartén a fuego medio-alto",
                "2. Cocina las pechugas de pollo hasta que estén doradas y cocidas",
                "3. Cocina las papas en agua hirviendo hasta que estén suaves",
                "4. Mezcla las papas cocidas con mantequilla y leche",
                "5. Sirve el pollo al grill con puré de papas",
            ],
        },
    },
    "Snacks": {
        "Palitos de Queso y Jamón": {
            "ingredientes": [
                "1 taza de queso rallado (parmesano o cheddar)",
                "1/2 taza de jamón picado",
                "1 paquete de palitos de masa para empanadas",
            ],
            "instrucciones": [
                "1. Mezcla el queso rallado y el jamón picado",
                "2. Coloca una cucharada de la mezcla en cada palito de masa",
                "3. Dobla los palitos y presiona los bordes para sellarlos",
                "4. Hornea en un horno precalentado a 180°C durante 12-15 minutos",
            ],
        },
        "Nachos con Salsa y Queso": {
            "ingredientes": [
                "1 bolsa de nachos",
                "1 taza de salsa de tomate",
                "1 taza de queso rallado (cheddar o mozzarella)",
                "1/4 taza de jalapeños picados (opcional)",
            ],
            "instrucciones": [
                "1. Coloca los nachos en una bandeja para hornear",
                "2. Cubre los nachos con salsa de tomate y queso rallado",
                "3. Agrega jalapeños picados si lo deseas",
                "4. Hornea en un horno precalentado a 180°C durante 5-7 minutos",
            ],
        },
        "Palitos de Zanahoria con Hummus": {
            "ingredientes": [
                "4 zanahorias grandes",
                "1 taza de hummus",
                "Sal y pimienta al gusto",
            ],
            "instrucciones": [
                "1. Corta las zanahorias en palitos",
                "2. Sirve los palitos de zanahoria con hummus para mojar",
                "3. Agrega sal y pimienta al gusto",
            ],
        },
    },
    "Postres": {
        "Tarta de Fresas con Crema": {
            "ingredientes": [
                "1 taza de harina",
                "1/2 taza de azúcar",
                "1/4 taza de mantequilla derretida",
                "2 tazas de fresas frescas",
                "1 taza de crema para batir",
            ],
            "instrucciones": [
                "1. Precalienta el horno a 180°C",
                "2. Mezcla la harina y el azúcar en un tazón",
                "3. Agrega la mantequilla derretida y mezcla hasta que esté suave",
                "4. Coloca la mezcla en un molde para tarta",
                "5. Hornea durante 20-25 minutos",
                "6. Cubre la tarta con fresas frescas y crema para batir",
            ],
        },
        "Brownies de Chocolate": {
            "ingredientes": [
                "1 taza de harina",
                "1 taza de azúcar",
                "1/2 taza de cacao en polvo",
                "1/2 taza de mantequilla derretida",
                "2 huevos",
            ],
            "instrucciones": [
                "1. Precalienta el horno a 180°C",
                "2. Mezcla la harina, el azúcar y el cacao en polvo en un tazón",
                "3. Agrega la mantequilla derretida y los huevos",
                "4. Mezcla hasta que esté suave",
                "5. Coloca la mezcla en un molde para brownies",
                "6. Hornea durante 25-30 minutos",
            ],
        },
        "Helado de Vainilla con Frutas": {
            "ingredientes": [
                "2 tazas de crema para batir",
                "1 taza de azúcar",
                "1 cucharadita de extracto de vainilla",
                "Frutas frescas (fresas, plátanos, etc.)",
            ],
            "instrucciones": [
                "1. Mezcla la crema para batir y el azúcar en un tazón",
                "2. Agrega el extracto de vainilla",
                "3. Bate la mezcla hasta que esté suave y cremosa",
                "4. Coloca la mezcla en un recipiente para helado",
                "5. Congela durante al menos 2 horas",
                "6. Sirve con frutas frescas",
            ],
        },
    },
    "Ensaladas": {
        "Ensalada de Lechuga y Tomate": {
            "ingredientes": [
                "2 tazas de lechuga fresca",
                "1 tomate grande",
                "1/4 taza de aceitunas negras",
                "2 cucharadas de aceite de oliva",
                "1 cucharada de vinagre de vino blanco",
            ],
            "instrucciones": [
                "1. Lava y corta la lechuga fresca",
                "2. Corta el tomate en rodajas",
                "3. Mezcla la lechuga y el tomate en un tazón",
                "4. Agrega las aceitunas negras",
                "5. Adereza con aceite de oliva y vinagre de vino blanco",
            ],
        },
        "Ensalada de Pollo y Aguacate": {
            "ingredientes": [
                "1 pechuga de pollo cocida",
                "1 aguacate maduro",
                "2 tazas de lechuga fresca",
                "1/4 taza de tomate cherry",
                "2 cucharadas de aceite de oliva",
            ],
            "instrucciones": [
                "1. Corta el pollo cocido en trozos pequeños",
                "2. Corta el aguacate en cubos",
                "3. Mezcla la lechuga fresca, el pollo y el aguacate en un tazón",
                "4. Agrega los tomates cherry",
                "5. Adereza con aceite de oliva",
            ],
        },
        "Ensalada de Quinoa y Vegetales": {
            "ingredientes": [
                "1 taza de quinoa cocida",
                "1 taza de zanahoria rallada",
                "1 taza de pepino picado",
                "1/4 taza de queso feta desmenuzado",
                "2 cucharadas de aceite de oliva",
            ],
            "instrucciones": [
                "1. Cocina la quinoa según las instrucciones del paquete",
                "2. Mezcla la quinoa cocida con la zanahoria rallada y el pepino picado",
                "3. Agrega el queso feta desmenuzado",
                "4. Adereza con aceite de oliva",
            ],
        },
    },
}

# Estructuras para recetas personalizadas, favoritos y lista de compras (persisten durante la sesión)
recetas_personalizadas = {}
favoritos = []
lista_compras = []  # lista de tuplas (producto, precio)

# ---------------------- FUNCIONES ---------------------- #

def mostrar_recetas(tipo):
    """Muestra las recetas de la categoría tipo con scrollbar vertical."""
    ventana = tk.Toplevel(root)
    ventana.title(f"{tipo}")
    ventana.geometry("600x500")  # tamaño de la ventana
    ventana.config(bg="#FFFDD0")

    # --- Canvas y scrollbar ---
    canvas = tk.Canvas(ventana, bg="#FFFDD0")
    scrollbar = tk.Scrollbar(ventana, orient="vertical", command=canvas.yview)
    canvas.configure(yscrollcommand=scrollbar.set)

    scrollbar.pack(side="right", fill="y")
    canvas.pack(side="left", fill="both", expand=True)

    # Frame que contiene todas las recetas
    scrollable_frame = tk.Frame(canvas, bg="#FFFDD0")
    canvas.create_window((0,0), window=scrollable_frame, anchor="nw")

    # Ajustar el scroll cuando cambie el tamaño del frame
    def actualizar_scroll(event):
        canvas.configure(scrollregion=canvas.bbox("all"))
    scrollable_frame.bind("<Configure>", actualizar_scroll)

    # --- Mostrar recetas ---
    opciones = {}
    if tipo in recetas:
        opciones.update(recetas[tipo])
    if tipo in recetas_personalizadas:
        opciones.update(recetas_personalizadas[tipo])

    if not opciones:
        tk.Label(scrollable_frame, text="No hay recetas disponibles", font=("Arial", 12), bg="#FFFDD0", fg="red").pack(pady=10)
        return

    for nombre, datos in opciones.items():
        frame = tk.Frame(scrollable_frame, bg="#FFFACD", bd=2, relief="groove")
        frame.pack(padx=10, pady=5, fill="x")

        tk.Label(frame, text=f"{nombre}", font=("Arial", 12, "bold"), bg="#FFFACD").pack(anchor="w", padx=5, pady=2)
        tk.Label(frame, text="Ingredientes:", font=("Arial", 10, "underline"), bg="#FFFACD").pack(anchor="w", padx=10)
        for ing in datos["ingredientes"]:
            tk.Label(frame, text=f" - {ing}", font=("Arial", 10), bg="#FFFACD").pack(anchor="w", padx=20)

        tk.Label(frame, text="Instrucciones:", font=("Arial", 10, "underline"), bg="#FFFACD").pack(anchor="w", padx=10, pady=2)
        for inst in datos.get("instrucciones", []):
            tk.Label(frame, text=inst, font=("Arial", 10), wraplength=500, justify="left", bg="#FFFACD").pack(anchor="w", padx=20)

        tk.Button(frame, text="❤️ Agregar a favoritos", bg="#FFB6C1", fg="black",
                  command=lambda n=nombre: agregar_favoritos(n)).pack(pady=5)

def agregar_favoritos(nombre):
    if nombre not in favoritos:
        favoritos.append(nombre)
        messagebox.showinfo("✅ Favorito", f"Receta '{nombre}' agregada a favoritos")
    else:
        messagebox.showwarning("⚠️ Ya está", "Esta receta ya está en favoritos")


def ver_favoritos():
    ventana = tk.Toplevel(root)
    ventana.title("Favoritos")
    ventana.config(bg="#FFFDD0")
    if not favoritos:
        tk.Label(ventana, text="No hay recetas en favoritos", font=("Arial", 12), bg="#FFFDD0", fg="red").pack(pady=10)
        return

    for nombre in favoritos:
        datos = None
        for dic in (recetas, recetas_personalizadas):
            for tipo in dic:
                if nombre in dic[tipo]:
                    datos = dic[tipo][nombre]
                    break
            if datos:
                break

        if datos:
            frame = tk.Frame(ventana, bg="#FFFACD", bd=2, relief="groove")
            frame.pack(padx=10, pady=5, fill="x")
            tk.Label(frame, text=f"{nombre}", font=("Arial", 12, "bold"), bg="#FFFACD").pack(anchor="w", padx=5, pady=2)
            tk.Label(frame, text="Ingredientes:", font=("Arial", 10, "underline"), bg="#FFFACD").pack(anchor="w", padx=10)
            for ing in datos["ingredientes"]:
                tk.Label(frame, text=f" - {ing}", font=("Arial", 10), bg="#FFFACD").pack(anchor="w", padx=20)
            tk.Label(frame, text="Instrucciones:", font=("Arial", 10, "underline"), bg="#FFFACD").pack(anchor="w", padx=10, pady=2)
            if isinstance(datos.get("instrucciones"), list):
                for inst in datos["instrucciones"]:
                    tk.Label(frame, text=inst, font=("Arial", 10), wraplength=500, justify="left", bg="#FFFACD").pack(anchor="w", padx=20)
            else:
                tk.Label(frame, text=datos.get("instrucciones", ""), font=("Arial", 10), wraplength=500, justify="left", bg="#FFFACD").pack(anchor="w", padx=20)


def agregar_receta_personalizada():
    ventana = tk.Toplevel(root)
    ventana.title("Agregar receta personalizada")
    ventana.config(bg="#FFB6C1")

    tk.Label(ventana, text="Tipo de receta:", font=("Arial", 12), bg="#FFB6C1").pack(pady=5)
    tipo_var = tk.StringVar(value="Desayuno")
    ttk.Combobox(ventana, textvariable=tipo_var,
                 values=["Desayuno", "Almuerzo", "Cena", "Snacks", "Postres", "Ensaladas"]).pack()

    tk.Label(ventana, text="Nombre de la receta:", font=("Arial", 12), bg="#FFB6C1").pack(pady=5)
    entry_nombre = tk.Entry(ventana, font=("Arial", 12))
    entry_nombre.pack()

    tk.Label(ventana, text="Ingredientes (separados por comas):", font=("Arial", 12), bg="#FFB6C1").pack(pady=5)
    entry_ingredientes = tk.Text(ventana, height=4, width=40, font=("Arial", 10), bg="#B0E0E6")
    entry_ingredientes.pack()

    tk.Label(ventana, text="Instrucciones:", font=("Arial", 12), bg="#FFB6C1").pack(pady=5)
    entry_instrucciones = tk.Text(ventana, height=4, width=40, font=("Arial", 10), bg="#B0E0E6")
    entry_instrucciones.pack()

    def guardar():
        tipo = tipo_var.get()
        nombre = entry_nombre.get().strip()
        ingredientes = [i.strip() for i in entry_ingredientes.get("1.0", "end-1c").split(",") if i.strip()]
        instrucciones = [i.strip() for i in entry_instrucciones.get("1.0", "end-1c").split("\n") if i.strip()]
        if not nombre:
            messagebox.showwarning("⚠️ Error", "Ingrese un nombre para la receta")
            return
        if tipo not in recetas_personalizadas:
            recetas_personalizadas[tipo] = {}
        recetas_personalizadas[tipo][nombre] = {"ingredientes": ingredientes, "instrucciones": instrucciones}
        messagebox.showinfo("✅ Éxito", f"Receta '{nombre}' agregada correctamente")
        ventana.destroy()

    tk.Button(ventana, text="Guardar", command=guardar, bg="#00CED1", fg="black").pack(pady=10)

    def ver_guardadas():
        ver_recetas_personalizadas()

    tk.Button(ventana, text="Ver recetas guardadas", command=ver_guardadas, bg="#87CEEB", fg="black").pack(pady=5)


def ver_recetas_personalizadas():
    ventana = tk.Toplevel(root)
    ventana.title("Recetas Personalizadas")
    ventana.config(bg="#FFFDD0")

    if not recetas_personalizadas:
        tk.Label(ventana, text="No hay recetas personalizadas guardadas", font=("Arial", 12), bg="#FFFDD0", fg="red").pack(pady=10)
        return

    for tipo, recs in recetas_personalizadas.items():
        tk.Label(ventana, text=f"🍽️ {tipo}", font=("Arial", 14, "bold"), bg="#FFFDD0").pack(anchor="w", padx=10, pady=5)
        for nombre, datos in recs.items():
            frame = tk.Frame(ventana, bg="#FFFACD", bd=2, relief="groove")
            frame.pack(padx=10, pady=5, fill="x")
            tk.Label(frame, text=f"{nombre}", font=("Arial", 12, "bold"), bg="#FFFACD").pack(anchor="w", padx=5, pady=2)
            tk.Label(frame, text="Ingredientes:", font=("Arial", 10, "underline"), bg="#FFFACD").pack(anchor="w", padx=10)
            for ing in datos["ingredientes"]:
                tk.Label(frame, text=f" - {ing}", font=("Arial", 10), bg="#FFFACD").pack(anchor="w", padx=20)
            tk.Label(frame, text="Instrucciones:", font=("Arial", 10, "underline"), bg="#FFFACD").pack(anchor="w", padx=10, pady=2)
            if isinstance(datos.get("instrucciones"), list):
                for inst in datos["instrucciones"]:
                    tk.Label(frame, text=inst, font=("Arial", 10), wraplength=500, justify="left", bg="#FFFACD").pack(anchor="w", padx=20)
            else:
                tk.Label(frame, text=datos.get("instrucciones", ""), font=("Arial", 10), wraplength=500, justify="left", bg="#FFFACD").pack(anchor="w", padx=20)
            tk.Button(frame, text="❤️ Agregar a favoritos", bg="#FFB6C1", fg="black",
                      command=lambda n=nombre: agregar_favoritos(n)).pack(pady=5)


def lista_compras_funcion():
    """Ventana para agregar productos y ver la lista con precios y total."""
    ventana = tk.Toplevel(root)
    ventana.title("Lista de compras")
    ventana.config(bg="#FFA07A")  # naranja pastel

    tk.Label(ventana, text="Producto:", font=("Arial", 12), bg="#FFA07A").pack(pady=5)
    entry_producto = tk.Entry(ventana, font=("Arial", 12), bg="#87CEFA")  # azul pastel
    entry_producto.pack()

    tk.Label(ventana, text="Precio:", font=("Arial", 12), bg="#FFA07A").pack(pady=5)
    entry_precio = tk.Entry(ventana, font=("Arial", 12), bg="#87CEFA")  # azul pastel
    entry_precio.pack()

    lista_frame = tk.Frame(ventana, bg="#FFA07A")
    lista_frame.pack(pady=10, fill="both", expand=True)

    def actualizar_lista():
        for widget in lista_frame.winfo_children():
            widget.destroy()
        total = 0.0
        if not lista_compras:
            tk.Label(lista_frame, text="No hay productos en la lista", bg="#FFA07A", font=("Arial", 12)).pack()
            return
        for prod, pr in lista_compras:
            tk.Label(lista_frame, text=f"{prod} - ${pr:.2f}", bg="#FFA07A", font=("Arial", 12)).pack(anchor="w", padx=10)
            total += pr
        tk.Label(lista_frame, text=f"Total aproximado: ${total:.2f}", bg="#FFA07A", font=("Arial", 12, "bold")).pack(pady=5)

    def agregar_producto():
        prod = entry_producto.get().strip()
        precio_text = entry_precio.get().strip()
        if not prod or not precio_text:
            messagebox.showwarning("⚠️", "Complete producto y precio")
            return
        try:
            precio = float(precio_text)
        except ValueError:
            messagebox.showerror("❌ Error", "Ingrese un precio válido (ej: 2.50)")
            return
        lista_compras.append((prod, precio))
        entry_producto.delete(0, "end")
        entry_precio.delete(0, "end")
        actualizar_lista()

    def limpiar_lista():
        if messagebox.askyesno("Confirmar", "¿Desea limpiar toda la lista de compras?"):
            lista_compras.clear()
            actualizar_lista()

    tk.Button(ventana, text="Agregar producto", command=agregar_producto, bg="#87CEFA", fg="black").pack(pady=5)
    tk.Button(ventana, text="Limpiar lista", command=limpiar_lista, bg="#FF6347", fg="white").pack(pady=5)

    actualizar_lista()


# ---------------------- INTERFAZ PRINCIPAL ---------------------- #
root = tk.Tk()
root.title("🍽️FOODIE🍽️")
root.geometry("650x600")
root.config(bg="#FFFDD0")  # fondo crema
tk_label = tk.Label(root, text="🍽️ FOODIE 🍽️", font=("Comic Sans MS", 24, "bold"), bg="#FFFDD0", fg="#FF1493")
tk_label.pack(pady=20)

# Apartados principales
botones_principales = [
    ("RECETAS📝", "#9370DB", lambda: abrir_recetas()),
    ("RECETAS PERSONALIZADAS📝", "#FFB6C1", agregar_receta_personalizada),
    ("LISTA DE COMPRAS📝", "#FFA07A", lista_compras_funcion),
    ("FAVORITOS❤️", "#FF69B4", ver_favoritos),
    ("Salir", "#4682B4", root.quit)
]

for texto, color, accion in botones_principales:
    tk.Button(root, text=texto, command=accion, font=("Arial", 14, "bold"), bg=color, fg="black",
              width=25, height=2, bd=0, relief="ridge").pack(pady=10)


# ---------------------- FUNCION PARA RECETAS ---------------------- #
def abrir_recetas():
    ventana = tk.Toplevel(root)
    ventana.title("RECETAS")
    ventana.config(bg="#9370DB")  # morado pastel

    categorias = ["Desayuno", "Almuerzo", "Cena", "Snacks", "Postres", "Ensaladas"]
    iconos = ["🥞", "🥘", "🍚", "🍪", "🍨", "🥗"]
    for cat, icon in zip(categorias, iconos):
        tk.Button(ventana, text=f"{cat}{icon}", bg="#98FB98", fg="black", font=("Arial", 12, "bold"),
                  width=20, height=2, command=lambda c=cat: mostrar_recetas(c)).pack(pady=5)


root.mainloop()