from flask import Flask, render_template, request

app = Flask(__name__)
PASS_MARK = 35


@app.route("/", methods=["GET", "POST"])
def home():
    result = error = None
    marks = [""] * 5
    if request.method == "POST":
        marks = [request.form.get(f"s{i}", "") for i in range(1, 6)]
        try:
            nums = [float(m) for m in marks]
            if not all(0 <= n <= 100 for n in nums):
                raise ValueError
            total = sum(nums)
            result = {
                "total": total,
                "percentage": round(total / 5, 2),
                "status": "PASS" if min(nums) >= PASS_MARK else "FAIL",
            }
        except ValueError:
            error = "Enter marks from 0 to 100 for all five subjects."
    return render_template("index.html", marks=marks, result=result, error=error)


if __name__ == "__main__":
    app.run(debug=True)
