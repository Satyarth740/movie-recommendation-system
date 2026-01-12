from flask import Flask, request, jsonify, render_template
import pickle

app = Flask(__name__)

with open("rules.pkl", "rb") as f:
    rules = pickle.load(f)

print(f"Rules loaded: {len(rules)}")

all_movies = sorted(
    list({
        item
        for rule in rules
        for stat in rule.ordered_statistics
        for item in stat.items_base
    })
)


movie_lookup = {movie.lower(): movie for movie in all_movies}

def recommend_movies(user_movies):
    user_movies = [m.lower() for m in user_movies]
    recommendations = set()

    for rule in rules:
        for stat in rule.ordered_statistics:
            base_items = {item.lower() for item in stat.items_base}

            if set(user_movies).issubset(base_items):
                for item in stat.items_add:
                    recommendations.add(item)

    return list(recommendations)


@app.route("/")
def home():
    return render_template("index.html", movies=all_movies)

@app.route("/recommend")
def recommend():
    movie = request.args.get("movie")

    if not movie:
        return jsonify({"recommendations": []})

    movie = movie.strip().lower()

    if movie not in movie_lookup:
        return jsonify({"recommendations": []})

    original_movie = movie_lookup[movie]
    recs = recommend_movies([original_movie])

    return jsonify({
        "input_movie": original_movie,
        "recommendations": recs
    })

if __name__ == "__main__":
    app.run(debug=True)
