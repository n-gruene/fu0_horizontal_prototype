##---------------------------------------##
#  /\_/\   /\_/\   /\_/\   /\_/\   /\_/\  #
# < cᴥc > < oᴥo > < TᴥT > < uᴥu > < xᴥx > #
#-----------------Nas&Nat-----------------#
# Prototyp Berichtsheft-App               #
##---------------------------------------##

from flask import Flask, render_template

app = Flask(__name__)

# pseudodaten je wochentag
TAGE = [
    {"name": "Montag", "datum": "19.10.2026", "stunden": "4.5h", "lernfelder": [2, 10, 11],
     "hinweis": "Hinweis des Ausbilders zur Zurückweisung: Nonumy eirmod tempor invidunt.",
     "taetigkeiten": [("Lorem ipsum dolor sit amet", 3), ("Et dolore magna aliquyam", 1.5)]},
    {"name": "Dienstag", "datum": "20.10.2026", "stunden": "3h", "lernfelder": [2, 10, 11],
     "taetigkeiten": [("At vero eos et accusam et justo duo dolores et ea rebum. Stet clita kasd gubergren, no sea takimata sanctus est Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet, consetetur sadipscing elitr, sed diam nonumy eirmod tempor invidunt ut labore et dolore magna aliquyam erat, sed diam voluptua. At vero eos et accusam et justo duo dolores et ea rebum. Stet clita kasd gubergren, no sea takimata sanctus est Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet, consetetur sadipscing elitr, sed diam nonumy eirmod tempor invidunt ut labore et dolore magna aliquyam erat, sed diam voluptua. At vero eos et accusam et justo duo dolores et ea rebum. Stet clita kasd gubergren, no sea takimata sanctus est Lorem ipsum dolor sit amet. Duis autem vel eum iriure dolor in hendrerit in vulputate velit esse molestie consequat, vel illum dolore eu feugiat nulla facilisis at vero eros et accumsan et iusto odio dignissim qui blandit praesent luptatum zzril delenit augue duis dolore te feugait nulla facilisi. Lorem ipsum dolor sit amet, consectetuer adipiscing elit, sed diam nonummy nibh euismod tincidunt ut laoreet dolore magna aliquam erat volutpat.  ", 2), ("Sed diam nonumy eirmod", 1)]},
    {"name": "Mittwoch", "datum": "21.10.2026", "stunden": "5.5h", "lernfelder": [2, 10, 11],
     "taetigkeiten": [("Consetetur sadipscing elitr", 2), ("Ut wisi enim ad minim veniam, quis nostrud exerci tation ullamcorper suscipit lobortis nisl ut aliquip ex ea commodo consequat. Duis autem vel eum iriure dolor in hendrerit in vulputate velit esse molestie consequat, vel illum dolore eu feugiat nulla facilisis at vero eros et accumsan et iusto odio dignissim qui blandit praesent luptatum zzril delenit augue duis dolore te feugait nulla facilisi.", 3.5)]},
    {"name": "Donnerstag", "datum": "22.10.2026", "stunden": "3.5h", "lernfelder": [2, 10, 11],
     "taetigkeiten": [("Et dolore magna aliquyam", 2), ("Nonumy eirmod tempor", 1.5)]},
    {"name": "Freitag", "datum": "23.10.2026", "stunden": "2h", "lernfelder": [2, 10, 11],
     "taetigkeiten": [("Lorem ipsum dolor sit amet", 1), ("Et dolore magna aliquyam", 1)]},
]

# neu
TAGE_NEU = [{"name": tag["name"], "datum": tag["datum"], "stunden": "0h", "lernfelder": [], "taetigkeiten": []} for tag in TAGE]

# fehler (mo)
TAGE_FEHLER = [
    {"name": "Montag", "datum": "19.10.2026", "stunden": "4.5h", "lernfelder": [2, 10, 11],
     "hinweis": "Hinweis des Ausbilders zur Zurückweisung: Nonumy eirmod tempor invidunt.",
     "taetigkeiten": [("Lorem ipsum dolor sit amet", 2), ("Et dolore magna aliquyam", 1), ("", "")]},
    {"name": "Dienstag", "datum": "20.10.2026", "stunden": "4.5h", "lernfelder": [2, 10, 11],
     "taetigkeiten": [("At vero eos et accusam et justo duo dolores et ea rebum. Stet clita kasd gubergren, no sea takimata sanctus est Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet, consetetur sadipscing elitr, sed diam nonumy eirmod tempor invidunt ut labore et dolore magna aliquyam erat, sed diam voluptua. At vero eos et accusam et justo duo dolores et ea rebum. Stet clita kasd gubergren, no sea takimata sanctus est Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet, consetetur sadipscing elitr, sed diam nonumy eirmod tempor invidunt ut labore et dolore magna aliquyam erat, sed diam voluptua. At vero eos et accusam et justo duo dolores et ea rebum. Stet clita kasd gubergren, no sea takimata sanctus est Lorem ipsum dolor sit amet. Duis autem vel eum iriure dolor in hendrerit in vulputate velit esse molestie consequat, vel illum dolore eu feugiat nulla facilisis at vero eros et accumsan et iusto odio dignissim qui blandit praesent luptatum zzril delenit augue duis dolore te feugait nulla facilisi. Lorem ipsum dolor sit amet, consectetuer adipiscing elit, sed diam nonummy nibh euismod tincidunt ut laoreet dolore magna aliquam erat volutpat.  ", 2), ("Sed diam nonumy eirmod", 1)]},
    {"name": "Mittwoch", "datum": "21.10.2026", "stunden": "4.5h", "lernfelder": [2, 10, 11],
     "taetigkeiten": [("Consetetur sadipscing elitr", 2), ("Ut wisi enim ad minim veniam, quis nostrud exerci tation ullamcorper suscipit lobortis nisl ut aliquip ex ea commodo consequat. Duis autem vel eum iriure dolor in hendrerit in vulputate velit esse molestie consequat, vel illum dolore eu feugiat nulla facilisis at vero eros et accumsan et iusto odio dignissim qui blandit praesent luptatum zzril delenit augue duis dolore te feugait nulla facilisi.", 2)]},
    {"name": "Donnerstag", "datum": "22.10.2026", "stunden": "4.5h", "lernfelder": [2, 10, 11],
     "taetigkeiten": [("Et dolore magna aliquyam", 2), ("Nonumy eirmod tempor", 1.5)]},
    {"name": "Freitag", "datum": "23.10.2026", "stunden": "3h", "lernfelder": [2, 10, 11],
     "taetigkeiten": [("Lorem ipsum dolor sit amet", 2), ("Et dolore magna aliquyam", 1)]},
]

# 1 zustand (zd) --> 1 route
@app.route("/")
def index():
    return render_template("index.html", tage=TAGE)

@app.route("/neu")
def neu():
    return render_template("neu.html", tage=TAGE_NEU)

@app.route("/fehler")
def fehler():
    return render_template("fehler.html", tage=TAGE_FEHLER, senden_gesperrt=True)

@app.route("/laden")
def laden():
    return render_template("laden.html")

@app.route("/ladefehler")
def ladefehler():
    return render_template("ladefehler.html")

if __name__ == "__main__":
    app.run(debug=True, port=1313)