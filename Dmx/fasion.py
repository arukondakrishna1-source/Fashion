from flask import Flask, render_template, request

app = Flask(__name__)

# Fashion logic
def suggest_outfit(top, bottom, color, occasion):

    if occasion == "College":
        suggestion = f"{color} {top} with {bottom} and sneakers"
        score = 8
    elif occasion == "Party":
        suggestion = f"Stylish {color} {top} with {bottom} and boots"
        score = 9
    elif occasion == "Interview":
        suggestion = f"Formal {color} {top} with {bottom} and black shoes"
        score = 7
    else:
        suggestion = f"Elegant {color} {top} with {bottom}"
        score = 8

    return suggestion, score


@app.route("/", methods=["GET", "POST"])
def index():

    suggestion = ""
    score = ""

    if request.method == "POST":
        top = request.form["top"]
        bottom = request.form["bottom"]
        color = request.form["color"]
        occasion = request.form["occasion"]

        suggestion, score = suggest_outfit(top, bottom, color, occasion)

    return render_template("index.html", suggestion=suggestion, score=score)


if __name__ == "__main__":
    app.run(debug=True)<!DOCTYPE html>
<html>
<head>
    <title>TrendMatch Fashion Designer</title>
    <link rel="stylesheet" href="/static/style.css">
</head>

<body>

<h1>TrendMatch Fashion Designer</h1>

<form method="POST">

<label>Top</label>
<select name="top">
<option>Shirt</option>
<option>T-Shirt</option>
<option>Jacket</option>
</select>

<label>Bottom</label>
<select name="bottom">
<option>Jeans</option>
<option>Trousers</option>
<option>Skirt</option>
</select>

<label>Color</label>
<input type="text" name="color" placeholder="Enter color">

<label>Occasion</label>
<select name="occasion">
<option>College</option>
<option>Party</option>
<option>Interview</option>
<option>Wedding</option>
</select>

<button type="submit">Get Trend Match</button>

</form>

{% if suggestion %}
<h2>Suggested Outfit:</h2>
<p>{{ suggestion }}</p>

<h3>Trend Score: {{ score }}/10</h3>
{% endif %}

</body>
</html>body{
font-family: Arial;
text-align:center;
background:#f5f5f5;
}

h1{
color:#d63384;
}

form{
background:white;
padding:20px;
width:300px;
margin:auto;
border-radius:10px;
}

select,input,button{
margin:10px;
padding:8px;
width:80%;
}

button{
background:#d63384;
color:white;
border:none;
}