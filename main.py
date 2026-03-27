import customtkinter 
customtkinter.set_appearance_mode("dark")

MAX_CHIFFRES = 9
pile_ecran = []
nombre_courant = None
operation_courante = None


def touche_appuyer(touche):
   print('touche :', touche) 
   if touche in ['0','1','2','3','4','5','6','7','8','9','.']:
       traiter_chiffre(touche) 
   elif touche in ['PLUS','MOINS','MULTIPLIER','DIVISER']:
       traiter_touche_operation(touche)
   elif touche == 'EGAL':
       execute_operation(operation_courante)
   elif touche == 'RESET':
       reset_calculatrice()
    
    
# rafraichir écran 
def update_ecran(value=False): 
    if value: 
        screen.configure(text=value[0:9])
    else: 
        screen.configure(text="0")
        
# recuperer les valeur en text
def _get_ecran_value():
    text = ''
    for num in pile_ecran:
        text += str(num)
    return text   # placé en dehors de la boucle
  
def _get_nombre_from_pile():
    text = _get_ecran_value()
    if text == "": # si rien n'est saisi 
        return 0 # on retourne 0 par défaut
    if '.' in pile_ecran:
        return float(text)
    else:
        return int(text)

# Fonction pour traiter les touches chiffre appuyer 
def traiter_chiffre(num):
    if len(pile_ecran) <  MAX_CHIFFRES:
        if num == '.' and '.' in pile_ecran:
            return
        pile_ecran.append(num)
        update_ecran(_get_ecran_value())
        
# Fonction pour traiter les touches d'operation 
def traiter_touche_operation(operation):
    global nombre_courant, operation_courante
    if nombre_courant is not None and operation_courante:
        execute_operation(operation_courante)
    if nombre_courant is None:
        nombre_courant = _get_nombre_from_pile()
    operation_courante = operation
    pile_ecran.clear()
            
def execute_operation(operation):
    global nombre_courant, operation_courante
    
    if operation is None or pile_ecran == []:
        return 
    if operation:
        nombre2= _get_nombre_from_pile()
        result= 0 
        if operation == 'PLUS':
            result = nombre_courant + nombre2
        elif operation == 'MOINS':
            result = nombre_courant - nombre2
        elif operation == 'MULTIPLIER':
            result = nombre_courant * nombre2
        elif operation == 'DIVISER':
            if nombre2 == 0: # uniquement quand c'est zéro 
                update_ecran("Erreur") 
                pile_ecran.clear() 
                nombre_courant = None 
                operation_courante = None
                return
            result = nombre_courant / nombre2
        
        # arrondir le résultat à 6 décimales max 
        nombre_courant = round(result, 6)
        pile_ecran.clear()
        update_ecran(str(nombre_courant))
        
                
def reset_calculatrice(): 
    global nombre_courant, operation_courante, pile_ecran 
    nombre_courant = None
    operation_courante = None 
    pile_ecran.clear() 
    update_ecran()               

app = customtkinter.CTk()
app.title("CalculatriceLari 1.0 ")
app.geometry("380x600")

screen_font = ('Courier', 40, 'bold')
screen = customtkinter.CTkLabel(app, text="0", font=screen_font)
screen.grid(row=0, column=0, sticky="E", padx=(10,10), pady=(20,30), columnspan=4)


font_button = ("Arial", 20, "bold")

btn_0 = customtkinter.CTkButton(app, text="0", font=font_button, width=75, height=75, command=lambda: touche_appuyer("0"))
btn_1 = customtkinter.CTkButton(app, text="1", font=font_button, width=75, height=75, command=lambda: touche_appuyer("1"))
btn_2 = customtkinter.CTkButton(app, text="2", font=font_button, width=75, height=75, command=lambda: touche_appuyer("2"))
btn_3 = customtkinter.CTkButton(app, text="3", font=font_button, width=75, height=75, command=lambda: touche_appuyer("3"))
btn_4 = customtkinter.CTkButton(app, text="4", font=font_button, width=75, height=75, command=lambda: touche_appuyer("4"))
btn_5 = customtkinter.CTkButton(app, text="5", font=font_button, width=75, height=75, command=lambda: touche_appuyer("5"))
btn_6 = customtkinter.CTkButton(app, text="6", font=font_button, width=75, height=75, command=lambda: touche_appuyer("6"))
btn_7 = customtkinter.CTkButton(app, text="7", font=font_button, width=75, height=75, command=lambda: touche_appuyer("7"))
btn_8 = customtkinter.CTkButton(app, text="8", font=font_button, width=75, height=75, command=lambda: touche_appuyer("8"))
btn_9 = customtkinter.CTkButton(app, text="9", font=font_button, width=75, height=75, command=lambda: touche_appuyer("9"))
btn_plus = customtkinter.CTkButton(app, text="+", font=font_button, width=75, height=180, command=lambda: touche_appuyer("PLUS"))
btn_moins = customtkinter.CTkButton(app, text="-", font=font_button, width=75, height=75, command=lambda: touche_appuyer("MOINS"))
btn_multiplier = customtkinter.CTkButton(app, text="x", font=font_button, width=75, height=75, command=lambda: touche_appuyer("MULTIPLIER"))
btn_diviser = customtkinter.CTkButton(app, text="÷", font=font_button, width=75, height=75, command=lambda: touche_appuyer("DIVISER"))
btn_point = customtkinter.CTkButton(app, text=".", font=font_button, width=75, height=75, command=lambda: touche_appuyer("."))
btn_egal = customtkinter.CTkButton(app, text="=", font=font_button, width=75, height=75, command=lambda: touche_appuyer("EGAL"))
btn_reset = customtkinter.CTkButton(app, text="CE", font=font_button, width=75, height=75, command=lambda: touche_appuyer("RESET"))
btn_0.grid(row=5, column=0, padx=(10,10), pady=(10,10))
btn_1.grid(row=4, column=0, padx=(10,10), pady=(10,10))
btn_2.grid(row=4, column=1, padx=(10,10), pady=(10,10))
btn_3.grid(row=4, column=2, padx=(10,10), pady=(10,10))
btn_4.grid(row=3, column=0, padx=(10,10), pady=(10,10))
btn_5.grid(row=3, column=1, padx=(10,10), pady=(10,10))
btn_6.grid(row=3, column=2, padx=(10,10), pady=(10,10))
btn_7.grid(row=2, column=0, padx=(10,10), pady=(10,10))
btn_8.grid(row=2, column=1, padx=(10,10), pady=(10,10))
btn_9.grid(row=2, column=2, padx=(10,10), pady=(10,10))
btn_plus.grid(row=4, column=3, padx=(10,10), pady=(10,10), rowspan=2)
btn_moins.grid(row=3, column=3, padx=(10,10), pady=(10,10))
btn_multiplier.grid(row=2, column=3, padx=(10,10), pady=(10,10))
btn_diviser.grid(row=1, column=3, padx=(10,10), pady=(10,10))
btn_point.grid(row=5, column=1, padx=(10,10), pady=(10,10))
btn_egal.grid(row=5, column=2, padx=(10,10), pady=(10,10))
btn_reset.grid(row=1, column=0, padx=(10,10), pady=(10,10))

app.mainloop()