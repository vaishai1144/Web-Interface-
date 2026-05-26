from flask import Flask, render_template
import os
from datetime import datetime

app = Flask(__name__)

# Restrict access to this base directory only
BASE_DIR = os.path.abspath(".")

@app.route('/')
@app.route('/explore/')
@app.route('/explore/<path:subpath>')
def explore(subpath=''):

    requested_path = os.path.abspath(
        os.path.join(BASE_DIR, subpath)
    )

    # Prevent access outside base directory
    if not requested_path.startswith(BASE_DIR):
        return "Access Denied!", 403

    # Check if path exists
    if not os.path.exists(requested_path):
        return "Path Not Found!", 404

    items = []

    try:

        for item in os.listdir(requested_path):

            item_path = os.path.join(requested_path, item)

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
        breadcrumbs=breadcrumbs
    )


if __name__ == '__main__':
    app.run(debug=True)