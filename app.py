from flask import Flask, render_template
import os

app = Flask(_name_)

@app.route('/')
def home():
    path = os.getcwd()

    items = []

    for item in os.listdir(path):
        full_path = os.path.join(path, item)

        if os.path.isdir(full_path):
            item_type = "Folder"
        else:
            item_type = "File"

        items.append({
            "name": item,
            "type": item_type
        })

    return render_template('index.html', items=items)

if _name_ == '_main_':
    app.run(debug=True)