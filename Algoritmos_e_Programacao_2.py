import time
bread = input("Qual tipo do pão? (ex: forma, francês, batata): ")
cheese = input("Qual tipo do queijo? (ex: mussarela, prato, cheddar): ")
ham = input("Qual tipo de presunto? (ex: cozido, peru): ")
print("--- Montando o Misto ---")
if bread == "forma" or bread == "francês" or "batata":
    print(f"Pegando o pão de {bread}, colocando o queijo {cheese} e o presunto {ham}, e levando para a chapa.")
    print("Misto no fogo... Deixando na chapa por 5 segundos...")
    time.sleep(5)
    print("Tirando da chapa...")
    print("Misto quente pronto!")
else:
    print("Tipo de pão não reconhecido. Não dá pra fazer o misto.")
