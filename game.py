import time

def texto_lento(texto, velocidade= 0.08 ) :
    for char in texto : 
        print(char, end= '',flush=True)
        time.sleep(velocidade) 
    print()

def limpar_tela () :
    print("\n" * 2)

def exibir_status():
    print("\n" + "=" *50 )
    print( f"Heroi | Nível")
    print( f"🩵 vida: 10/ 100")
    print( f"🧪 poções: 3")
    print(f"🌟 XP: 250/3")
    print(f"💰 ouro: 12")
    print(f"="*50)

texto_lento("="*50)
texto_lento("Python Mini RPG")  
limpar_tela()
exibir_status()