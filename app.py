from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

todos = []

@app.route('/')
def index():
    return render_template('index.html', todos=todos)

@app.route('/add', methods=['POST'])
def add():
    title = request.form.get('title')
    if title:
        todos.append({'title': title.strip(), 'done': False})
    return redirect(url_for('index'))

@app.route('/toggle/<int:item_id>')
def toggle(item_id):
    if 0 <= item_id < len(todos):
        todos[item_id]['done'] = not todos[item_id]['done']
    return redirect(url_for('index'))

@app.route('/delete/<int:item_id>')
def delete(item_id):
    if 0 <= item_id < len(todos):
        todos.pop(item_id)
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)
