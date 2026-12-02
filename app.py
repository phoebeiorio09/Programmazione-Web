from flask import Flask, render_template, url_for
app=Flask(__name__)
@app.route("/")
def homepage():
    lista_spese=["Mutuo casa", "Assicurazione auto","Assicurazione sulla vita", "Bollette luce", "Bollette gas", "Bollette acqua", "Bollette riscaldamento", "Bollette internet", "Spese condominiali", "Alimentazioni", "Trasporti", "Salute", "Istruzione figli", "Manutenzione auto", "Spese per la casa", "Eventi e festività", "Fondi di risparmi", "Risparmi", "Altro"]
   
    return render_template("base.html", spese=lista_spese)

@app.route("/inseriscispesa")
def inseriscispesa():
    return render_template("inseriscispesa.html")

@app.route("/visualizzagrafico")
def visualizzagrafico():
    return render_template("visualizzagrafico.html")

@app.route("/tuttelespese")
def tuttelespese():
    return render_template("tuttelespese.html")





if __name__=="__main__":
    app.run(debug=True)