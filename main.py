from flask import Flask, render_template, url_for
from manager_bd import connect_bd, create_tables, insert_values, all_products
from manager_media import connect_bd_1, create_tables_1, insert_values_1, all_lessons

app= Flask(__name__)
bd_path = 'origami.db'
create_tables(bd_path)
insert_values(bd_path)
create_tables_1(bd_path)
insert_values_1(bd_path)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/main")
def main():
    return render_template("main.html")

@app.route("/story")
def story():
    return render_template("story.html")

@app.route("/bd")
def bd():
    return render_template("bd.html", products = all_products(bd_path))

@app.route("/media")
def media():
    return render_template("media.html", lessons = all_lessons(bd_path))

if __name__=="__main__":
    app.run(debug=True, port=8000)