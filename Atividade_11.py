import random

pecas_boas = 0
defeitos_seguidos = 0
total_pecas_inspecionadas = 0

print("INÍCIO DO CONTROLE DE QUALIDADE DE LOTE")


while defeitos_seguidos < 5:
    total_pecas_inspecionadas = total_pecas_inspecionadas + 1

    
    status_peca = random.randint(0, 1)

    if status_peca == 1:
        
        pecas_boas = pecas_boas + 1
        defeitos_seguidos = 0  
        print(f"Peça {total_pecas_inspecionadas}: OK (Boas: {pecas_boas}, Defeitos Seguidos: {defeitos_seguidos})")
    else:
        
        defeitos_seguidos = defeitos_seguidos + 1
        print(f"Peça {total_pecas_inspecionadas}: DEFEITO (Boas: {pecas_boas}, Defeitos Seguidos: {defeitos_seguidos})")

print("\n--- FIM DA INSPEÇÃO DO LOTE ---")
print(f"MOTIVO DA PARADA: Foram encontradas 5 peças defeituosas seguidas.")
print(f"Total de peças inspecionadas: {total_pecas_inspecionadas}")
print(f"Total de peças BOAS no lote: {pecas_boas}")