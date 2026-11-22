from flask import Flask, request
import os
app = Flask(__name__)
if not os.path.exists("chipsa_info.txt"):
    with open("chipsa_info.txt", "w", encoding="utf-8") as f:
        f.write("Описание вкусов чипсоооов 2026:\n1. Краб - классика. Отлично заходит под кино с большой компанией\n2. Сметана и грибы - возвращение культового вкуса 2к15, подойдет для любого настроения\n3. Лосось - для тех, кто хочет отличиться или разнообразить привычные вкусы")
@app.route('/')
def index():
    search_query = request.args.get('search', '')
    html_content = f"""
    <!DOCTYPE html>
    <html lang="ru">
    <head>
        <meta charset="UTF-8">
        <title>Интернет-магазин чипсооов</title>
        <style>
            body {{
                font-family: 'Times New Roman', Times, serif;
                margin: 40px;
                background-color: #FFC0CB;
                color: #2b2d42;
            }}
            .container {{
                max-width: 800px;
                margin: 0 auto;
                background: #fff0f3;
                padding: 30px;
                border-radius: 12px;
                box-shadow: 0 4px 15px rgba(0,0,0,0.1);
                border: 2px solid #ffb3c1;
            }}
            h1 {{
                text-align: center;
                color: #9b2226;
                margin-bottom: 25px;
            }}
            .search-form {{
                display: flex;
                justify-content: center;
                gap: 10px;
                margin-bottom: 25px;
            }}
            input[type="text"] {{
                width: 60%;
                padding: 8px 12px;
                border: 1px solid #d90429;
                border-radius: 6px;
                font-family: 'Times New Roman', Times, serif;
                font-size: 16px;
            }}
            input[type="submit"] {{
                background-color: #d90429;
                color: white;
                border: none;
                padding: 8px 16px;
                border-radius: 6px;
                font-family: 'Times New Roman', Times, serif;
                font-size: 16px;
                cursor: pointer;
            }}
            input[type="submit"]:hover {{
                background-color: #8d0801;
            }}
            .search-result {{
                text-align: center;
                margin-bottom: 20px;
                font-size: 18px;
            }}
            .products-grid {{
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
                gap: 15px;
                margin: 20px 0;
            }}
            .product-card {{
                background: white;
                border: 1px solid #ffccd5;
                padding: 15px;
                border-radius: 8px;
                text-align: center;
                box-shadow: 0 2px 5px rgba(0,0,0,0.05);
            }}
            .product-card h3 {{
                margin: 10px 0;
                color: #d90429;
            }}
            .download-section {{
                margin-top: 30px;
                text-align: center;
                border-top: 1px dashed #d90429;
                padding-top: 20px;
            }}
            a {{
                color: #d90429;
                text-decoration: none;
                font-weight: bold;
            }}
            a:hover {{
                text-decoration: underline;
            }}
        </style>
    </head>
    <body>
        <div class="container">
            <h1> Официальный магазин чипсооов</h1>
            <form action="/" method="GET" class="search-form">
                <input type="text" name="search" placeholder="Найди свой любимый вкус..." value="{search_query}">
                <input type="submit" value="Найти чипсы">
            </form>
            <hr style="border: 0; border-top: 1px solid #ffb3c1;">
            <div class="search-result">
                Результаты поиска для запроса: <b>{search_query}</b>
            </div>
            <div class="products-grid">
                <div class="product-card">
                    <h3>Сметана и грибы</h3>
                    <p>(150г) — 249 руб.</p>
                </div>
                <div class="product-card">
                    <h3>Соль и перец</h3>
                    <p>(150г) — 329 руб.</p>
                </div>
                <div class="product-card">
                    <h3>Краб</h3>
                    <p>(150г) — 139 руб.</p>
                </div>
            </div>
            <div class="download-section">
                <br>
                <a href="/download?file=chipsa_info.txt"> Описание вкусов (txt)</a>
            </div>
        </div>
    </body>
    </html>
    """
    return html_content
@app.route('/download')
def download():
    filename = request.args.get('file', 'chipsa_info.txt')
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            content = f.read()
        return f"<div style='font-family: Times New Roman; margin: 40px;'><pre>{content}</pre><br><a href='/'>На главную</a></div>"
    except Exception as e:
        return f"<div style='font-family: Times New Roman; margin: 40px;'><h3> Доступ запрещен ({e})</h3><br><a href='/'>На главную</a></div>"
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8060, debug=True) 
