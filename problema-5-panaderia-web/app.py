from flask import Flask, render_template, request

app = Flask(__name__)

# Definición de productos y precios
PRODUCTS = {
    'panes': {
        'integral': {'nombre': 'Pan Integral', 'precio': 2000},
        'frances': {'nombre': 'Pan Francés', 'precio': 3000},
        'queso': {'nombre': 'Pan de Queso', 'precio': 1000},
    },
    'pasteles': {
        'chocolate': {'nombre': 'Pastel de Chocolate', 'precio': 6000},
        'manzana': {'nombre': 'Pastel de Manzana', 'precio': 5000},
    }
}

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        # Procesar cálculo
        subtotal = 0
        cantidades = {}
        
        # Calcular panes
        for key in PRODUCTS['panes']:
            raw_val = request.form.get(f'cant_{key}', 0)
            try:
                qty = max(0, int(raw_val or 0))
            except (ValueError, TypeError):
                qty = 0
            cantidades[key] = qty
            subtotal += qty * PRODUCTS['panes'][key]['precio']
            
        # Calcular pasteles
        for key in PRODUCTS['pasteles']:
            raw_val = request.form.get(f'cant_{key}', 0)
            try:
                qty = max(0, int(raw_val or 0))
            except (ValueError, TypeError):
                qty = 0
            cantidades[key] = qty
            subtotal += qty * PRODUCTS['pasteles'][key]['precio']
            
        # Calcular descuento
        descuento = 0
        if subtotal > 10000:
            descuento = subtotal * 0.20
            
        total_final = subtotal - descuento
        
        return render_template('index.html', 
                               products=PRODUCTS, 
                               calculado=True,
                               subtotal=subtotal, 
                               descuento=descuento, 
                               total_final=total_final,
                               cantidades=cantidades,
                               **cantidades)
                               
    return render_template('index.html', 
                           products=PRODUCTS, 
                           calculado=False, 
                           cantidades={},
                           integral=0, 
                           frances=0, 
                           queso=0, 
                           chocolate=0, 
                           manzana=0)

if __name__ == '__main__':
    app.run(debug=True)
