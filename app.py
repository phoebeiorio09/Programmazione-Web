from flask import Flask, render_template, url_for, request
app=Flask(__name__)

lista_spese=["Mutuo casa", "Assicurazione auto","Assicurazione sulla vita", "Bollette luce", "Bollette gas", "Bollette acqua", "Bollette riscaldamento", "Bollette internet", "Spese condominiali", "Alimentazioni", "Trasporti", "Salute", "Istruzione figli", "Manutenzione auto", "Spese per la casa", "Eventi e festività", "Fondi di risparmi", "Risparmi", "Altro"]

@app.route("/")
def homepage():
    return render_template("homepage.html", spese=lista_spese)

@app.route("/inseriscispesa", methods=["GET","POST"])
def inseriscispesa():
    if request.method == "POST":
        descrizione=request.form["descrizione"]
        importo=request.form["importo"]
        return render_template("risposta.html", descrizione=descrizione, importo=importo)
    return render_template("inseriscispesa.html", spese=lista_spese)

@app.route("/visualizzagrafico")
def visualizzagrafico():
    return render_template("visualizzagrafico.html", spese=lista_spese)

@app.route("/tuttelespese")
def tuttelespese():
    return render_template("tuttelespese.html", spese=lista_spese)





if __name__=="__main__":
    app.run(debug=True)
