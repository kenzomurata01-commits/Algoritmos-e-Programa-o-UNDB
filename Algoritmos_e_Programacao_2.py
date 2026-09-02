import time
pao = input("Qual tipo do pão? (ex: forma, francês, batata): ")
queijo = input("Qual tipo do queijo? (ex: mussarela, prato, cheddar): ")
presunto = input("Qual tipo de presunto? (ex: cozido, peru): ")
print("--- Montando o Misto ---")
if pao == "forma" or pao == "francês" or "batata":
    print("Pegando o pão de " + pao + ", colocando o queijo " + queijo + " e o presunto " + presunto + ", e levando para a chapa.")
    print("Misto no fogo... Deixando na chapa por 5 segundos...")
    time.sleep(5)
    print("Tirando da chapa...")
    print("Misto quente pronto!")
else:
    print("Tipo de pão não reconhecido. Não dá pra fazer o misto.")
