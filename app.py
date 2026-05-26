from flask import Flask, render_template
import os
from datetime import datetime

app = Flask(__name__)

BASE_DIR = os.path.expanduser("~")


@app.route('/')
@app.route('/explore/')
@app.route('/explore/<path:subpath>')
def explore(subpath=''):

    current_path = os.path.join(BASE_DIR, subpath)

    items = []

    try:

        for item in os.listdir(current_path):

            item_path = os.path.join(current_path, item)

            items.append({
                "name": item,
                "is_dir": os.path.isdir(item_path),
                "path": os.path.relpath(item_path, BASE_DIR),
                "size": os.path.getsize(item_path),
                "modified": datetime.fromtimestamp(
                    os.path.getmtime(item_path)
                ).strftime('%d-%m-%Y %H:%M')
            })

    except Exception as e:
        return f"Error: {e}"

    breadcrumbs = []

    if subpath:

        parts = subpath.split(os.sep)

        for i in range(len(parts)):

            breadcrumbs.append({
                "name": parts[i],
                "path": os.sep.join(parts[:i + 1])
            })

    return render_template(
        "index.html",
        items=items,
        current_path=subpath,
        breadcrumbs=breadcrumbs
    )


if __name__ == '__main__':
    app.run(debug=True)