from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def profile():

    profile_data = None

    if request.method == 'POST':

        name = request.form['name']
        bio = request.form['bio']
        image = request.form['image']

        profile_data = {
            'name': name,
            'bio': bio,
            'image': image
        }

    return render_template('profile.html', profile=profile_data)

if __name__ == '__main__':
    app.run(debug=True) 