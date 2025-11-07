### Autore: Niccolò Boanini (7197315) - Novembre 2025 ###
### Set di Esercizi 1: Analisi delle proprietà delle S-Box (3.3) ###

# S-Box 1 (S1) dello standard DES
# Trovata su: https://it.wikipedia.org/wiki/Informazioni_aggiuntive_su_DES
# E consultabile anche su: W. Stallings. Cryptography and Network Security: Principles and Practices. Prentice Hall, 4th edition, 2006.
S1_BOX = [
    #     0   1   2   3   4   5   6   7   8   9  10  11  12  13  14  15
    [ 14,  4, 13,  1,  2, 15, 11,  8,  3, 10,  6, 12,  5,  9,  0,  7],  # 00
    [  0, 15,  7,  4, 14,  2, 13,  1, 10,  6, 12, 11,  9,  5,  3,  8],  # 01
    [  4,  1, 14,  8, 13,  6,  2, 11, 15, 12,  9,  7,  3, 10,  5,  0],  # 10
    [ 15, 12,  8,  2,  4,  9,  1,  7,  5, 11,  3, 14, 10,  0,  6, 13]   # 11
]


# Funzione di lookup per S-Box 1: permette di ottenere l'output a 4 bit dato un input a 6 bit
def lookup_s1(input_6bit):
    """
    Esegue il lookup sulla S-Box 1.
    L'input è un intero a 6 bit (da 0 a 63).
    L'output è un intero a 4 bit (da 0 a 15).
    """

    # 1. Estrarre i bit esterni per la RIGAx
    #    (Il primo bit (bit 5) e l'ultimo bit (bit 0))
    #    (Input: b5 b4 b3 b2 b1 b0)

    # Prende il bit 5 (il primo)
    bit_5 = (input_6bit >> 5) & 1 # Sposta a destra di 5 e prende l'ultimo bit
    # Prende il bit 0 (l'ultimo)
    bit_0 = input_6bit & 1 # Prende l'ultimo bit direttamente eseguendo AND con 1 (cioè fa un mask)

    # Combina i due bit per trovare l'indice di riga (0, 1, 2, o 3)
    row_index = (bit_5 * 2) + bit_0 # bit_5 è il bit più significativo, quindi moltiplichiamo per 2^1=2

    # 2. Estrarre i 4 bit centrali per la COLONNA
    #    (bit 4, 3, 2, 1)

    # Sposta tutto a destra di 1, poi prende gli ultimi 4 bit
    col_index = (input_6bit >> 1) & 0b1111 # 0b1111 è 15 in binario, che corrisponde a 4 bit a 1

    # 3. Eseguire il lookup
    output_4bit = S1_BOX[row_index][col_index] # Ottiene il valore dalla S-Box

    return output_4bit # Ritorna l'output a 4 bit come intero ottenuto dalla S-Box

# --- Esempio di test della funzione lookup_s1 ---
# Proviamo con un esempio, simile a quello delle note (input 000111)
# 000111 in binario è 7 in decimale.
test_input = 7 # binario 000111
test_output = lookup_s1(test_input)
print(f"Test S-Box 1 con input {test_input} (binario 000111):")
print(f"  - Riga selezionata: {(test_input >> 5) & 1}{(test_input & 1)} (binario 01 -> riga 1)")
print(f"  - Colonna selezionata: {(test_input >> 1) & 15} (binario 0011 -> colonna 3)")
print(f"  - Output trovato: {test_output} (S1[1][3] = 4 che è 1001 in binario)")

import numpy as np

# --- Esercizio 3.3, Punti 1, 2, 3: Calcolo SAC ---

M = 6  # bit di input (m)
N = 4  # bit di output (n)
NUM_INPUTS = 2**M  # 2^6 = 64 (tutti i possibili input a 6 bit)

# 1. Creiamo la tabella per i conteggi (la tua |\Delta_ij|)
#    6 righe (per input i=0..5), 4 colonne (per output j=0..3)
sac_counts = np.zeros((M, N), dtype=int) # Inizializza una matrice 6x4 di zeri

print(f"Inizio calcolo SAC per S-Box 1 (S1)...")
print(f"Iterazione su {NUM_INPUTS} possibili input...")

# Ciclo su tutti i possibili input x (da 0 a 63)
for x in range(NUM_INPUTS):
    # Calcola l'output originale Y = S(x)
    y_original = lookup_s1(x) # Ottiene l'output originale per l'input x

    # Ciclo su ogni bit di INPUT 'i' (da 0 a 5)
    for i in range(M):
        # 2. Inverti l'i-esimo bit dell'input x per creare x^(i)

        # L'operazione (1 << i) crea una mask (es. 000100 per i=2)
        # L'operazione XOR (^) inverte quel singolo bit
        x_inverted = x ^ (1 << i)

        # Calcola l'output modificato Y^(i) = S(x^(i))
        y_inverted = lookup_s1(x_inverted)

        # 3. Trova quali bit di output sono cambiati
        #    Se Y_j != Y_j^(i), il j-esimo bit di 'diff' sarà 1.
        diff = y_original ^ y_inverted # diff è un intero a 4 bit che indica quali bit sono cambiati

        # Ciclo su ogni bit di OUTPUT 'j' (da 0 a 3)
        for j in range(N): # j=0..3 se N=4
            # Controlla se il j-esimo bit di 'diff' è 1
            # (mask >> j) & 1 estrae il j-esimo bit
            if (diff >> j) & 1:
                # Se il bit j è cambiato, incrementa il contatore
                sac_counts[i][j] += 1

print("Calcolo SAC completato.")

# 4. Calcola le probabilità a_ij
sac_probabilities = sac_counts / NUM_INPUTS # Divide ogni conteggio per NUM_INPUTS per ottenere le probabilità

# --- Punto 3: Tabulare i valori a_ij ---
# si stampa la tabella delle probabilità a_ij in modo leggibile
print("\n--- Tabella delle probabilità SAC (a_ij) per S1 ---")
print("       Output j=0  j=1  j=2  j=3")
print("Input i")
for i in range(M):
    # Formattiamo la riga per una stampa chiara
    row_str = f"  i={i}   [ "
    for j in range(N):
        row_str += f"{sac_probabilities[i][j]:.4f} "
    row_str += "]"
    print(row_str)

# --- Punto 3: Trovare lo scostamento massimo ---
print("\n--- Analisi Scostamento SAC |0.5 - a_ij| ---")
# Calcola lo scostamento assoluto da 0.5
deviations = np.abs(0.5 - sac_probabilities) # Matrice delle deviazioni (deviations)

# Trova l'indice (i, j) del valore massimo
max_dev_index = np.unravel_index(np.argmax(deviations), deviations.shape) # Ottiene gli indici (i, j) del massimo scostamento
max_deviation = deviations[max_dev_index] # Valore massimo di scostamento
i, j = max_dev_index # Estrae gli indici i e j

print(f"Valore ideale per SAC: 0.5") # Valore ideale per SAC (per definizione)
print(f"Scostamento massimo trovato: {max_deviation:.4f}") # Stampa lo scostamento massimo
print(f"Posizione (i, j): (Input i={i}, Output j={j})") # Stampa la posizione (i, j)
print(f"Valore a_ij corrispondente: {sac_probabilities[i, j]:.4f}") # Stampa il valore a_ij corrispondente



# --- Esercizio 3.3, Punto 4: Calcolo BIC ---

print(f"\n\n--- Inizio calcolo BIC per S-Box 1 (S1) ---") # si estende il calcolo SAC per BIC

# Creiamo una tabella 3D per i conteggi b_ijk
# 6 (input i), 4 (output j), 4 (output k)
bic_counts = np.zeros((M, N, N), dtype=int)

# Eseguiamo gli stessi cicli principali di prima
for x in range(NUM_INPUTS): # Per ogni possibile input x
    y_original = lookup_s1(x) # Calcola l'output originale Y = S(x)

    for i in range(M):
        x_inverted = x ^ (1 << i) # Inverti l'i-esimo bit dell'input x
        y_inverted = lookup_s1(x_inverted) # Calcola l'output modificato Y^(i) = S(x^(i))
        diff = y_original ^ y_inverted # Trova quali bit di output sono cambiati

        # Ora abbiamo cicli annidati per le coppie di output (j, k)
        for j in range(N):
            # (mask >> j) & 1 estrae il j-esimo bit
            j_changed = (diff >> j) & 1 # Controlla se il j-esimo bit è cambiato effettuando uno shift e un AND con 1 (ottiene 1 se è cambiato, 0 altrimenti)

            # Non ha senso confrontare un bit con se stesso
            for k in range(N):
                if j == k:
                    continue # Saltiamo i casi j=k

                k_changed = (diff >> k) & 1 # Controlla se il k-esimo bit è cambiato (con un shift e un AND con 1 come sopra)

                # Controlliamo se ENTRAMBI i bit sono cambiati
                if j_changed and k_changed:     # Se entrambi i bit j e k sono cambiati quindi incrementiamo il contatore b_ijk di BiC
                    bic_counts[i, j, k] += 1

print("Calcolo BIC completato.")

# Calcoliamo le probabilità b_ijk
bic_probabilities = bic_counts / NUM_INPUTS # Divide ogni conteggio per NUM_INPUTS per ottenere le probabilità

# --- Punto 4: Calcolare e tabulare gli scostamenti BIC ---
print("\n--- Analisi Scostamento BIC |(a_ij * a_ik) - b_ijk| ---")

max_bic_deviation = 0.0 # Inizializziamo il massimo scostamento BIC
max_bic_indices = (0, 0, 0) # Inizializziamo gli indici del massimo scostamento BIC come una tupla di tre zeri

# Iteriamo su tutte le combinazioni i, j, k
for i in range(M):
    print(f"\n--- Scostamenti per Input i={i} ---")
    for j in range(N):
        for k in range(N):
            if j >= k:
                # Calcoliamo solo per j < k per evitare duplicati (es. j=1,k=2 e j=2,k=1)
                continue

            # Prendiamo i valori SAC calcolati nel passo precedente
            a_ij = sac_probabilities[i, j] # a_ij: probabilità che il bit di output j cambi quando si inverte il bit di input i
            a_ik = sac_probabilities[i, k] # a_ik: probabilità che il bit di output k cambi quando si inverte il bit di input i

            # Prendiamo il valore BIC appena calcolato
            b_ijk = bic_probabilities[i, j, k] # b_ijk: probabilità che entrambi i bit j e k cambino quando si inverte il bit i

            # Calcoliamo la deviazione
            deviation = np.abs((a_ij * a_ik) - b_ijk) # Scostamento BIC

            print(f"  (i={i}, j={j}, k={k}): |({a_ij:.3f} * {a_ik:.3f}) - {b_ijk:.3f}| = {deviation:.4f}") # Stampa lo scostamento calcolato

            # Teniamo traccia del massimo
            if deviation > max_bic_deviation: # Se lo scostamento corrente è maggiore del massimo trovato finora
                max_bic_deviation = deviation # Aggiorniamo il massimo scostamento
                max_bic_indices = (i, j, k) # Aggiorniamo gli indici corrispondenti

print("\n--- Risultato Finale BIC ---")
print(f"Valore ideale per lo scostamento BIC: 0.0") # Valore ideale per lo scostamento BIC (per definizione)
print(f"Scostamento BIC massimo trovato: {max_bic_deviation:.4f}") # Stampa il massimo scostamento BIC trovato
print(f"Posizione (i, j, k): {max_bic_indices}") # Stampa la posizione (i, j, k) del massimo scostamento
print(f"Valore b_ijk corrispondente: {bic_probabilities[max_bic_indices]:.4f}") # Stampa il valore b_ijk corrispondente al massimo scostamento
