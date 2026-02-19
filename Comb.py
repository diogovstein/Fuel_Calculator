import tkinter as tk
#criando o app
comb=tk.Tk()
comb.title("Melhor combustivel")
comb.geometry("300x400")

#frame do topo
head=tk.Frame(comb, bg="green")
head.pack(fill='x')

#frame conteúdo
main=tk.Frame(comb, bg="blue")
main.pack(expand="True", fill='both')


#frame rodapé
footer=tk.Frame(comb, bg="red")
footer.pack(fill='x')


#funções
def calcular():
    try:
        alc=float(va.get())
        gas=float(vg.get())
        ref=alc/gas
        if(ref>=0.7):
            resp.set("Gasolina")
        else:
            resp.set("Álcool")
    except ValueError:
        resp.set("Digite os valores em reais")

def limpar():
    va.delete(0, tk.END)
    vg.delete(0, tk.END)
    resp.set("")

#widgets
tk.Label(head, text="Calculo de melhor Combustível").pack()

tk.Label(main, text="Álcool R$",fg="white", bg="blue", font=("Arial", 14)).grid(row=0, column=1, padx=5, pady=5)
tk.Label(main, text="Gasolina R$", fg="white", bg="blue").grid(row=0, column=2, padx=5, pady=5)
va=tk.Entry(main)
va.grid(row=1, column=1, padx=5, pady=5)
vg=tk.Entry(main)
vg.grid(row=1, column=2, padx=5, pady=5)
btnCalc=tk.Button(main, text="Calcular", command=calcular, width=10)
btnCalc.grid(row=2, column=1, padx=5, pady=5)
btnLimpar=tk.Button(main, text="Limpar", command=limpar)
btnLimpar.grid(row=2, column=2, padx=5, pady=5)

tk.Label(footer, text="Melhor opção: ", font=("Arial", 14)).grid(row=0, column=0, padx=5, pady=5)
resp=tk.StringVar()
tk.Label(footer, textvariable=resp, font=("Arial", 14)).grid(row=0, column=1, padx=5, pady=5)

#loop que mantém aberto a tela
comb.mainloop()