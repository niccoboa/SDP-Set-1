### Autore: Niccolò Boanini (7197315) - Novembre 2025 ###
### Set di Esercizi 1: Analisi delle frequenze di un testo (3.1) ###


import matplotlib.pyplot as plt # Per il plotting degli istogrammi di frequenza
import numpy as np # Per operazioni numeriche efficienti
from collections import Counter # Per il conteggio efficiente degli m-grammi
import math # Per calcoli matematici (es. logaritmi)


def get_m_grams(text, m):
    """
    Estrae una lista di m-grammi (blocchi di m lettere) non sovrapposti
    dal testo.
    [NB: avanziamo di 'm' ogni volta.]
    """
    m_grams = [] # Lista per memorizzare gli m-grammi
    for i in range(0, len(text) - m + 1, m): # Passo di 'm' per non sovrapporre
        m_grams.append(text[i:i+m]) # Aggiunge l'm-gramma alla lista
    return m_grams # Ritorna la lista di m-grammi

def calculate_ic(distribution_dict):
    """
    Calcola l'Indice di Coincidenza (approssimato) come somma
    del quadrato delle probabilità (IC approx = sum(p_i^2)).
    """
    ic = 0.0
    for p in distribution_dict.values(): # Itera sulle probabilità
        ic += p**2 # Aggiunge il quadrato della probabilità
    return ic # Ritorna l'IC calcolato

def calculate_entropy(distribution_dict): 
    """
    Calcola l'Entropia di Shannon in bit.
    H = -sum(p_i * log2(p_i))
    """
    entropy = 0.0
    for p in distribution_dict.values(): # Itera sulle probabilità
        if p > 0: # Evitiamo log(0)
            entropy -= p * math.log2(p) # Aggiunge il contributo all'entropia
    return entropy # Ritorna l'entropia calcolata


with open("chapter01.txt", "r", encoding="utf-8") as f: # Apriamo il file di testo
    cleaned_text = f.read() # Leggiamo tutto il contenuto

N_total_letters = len(cleaned_text) # Conta il numero totale di lettere nel testo pulito
print(f"Numero totale di lettere nel testo pulito: {N_total_letters}")
print("--- Anteprima Testo Pulito ---")
print(cleaned_text[:70] + "...") # Stampa i primi 70 caratteri del testo pulito (anteprima)

"""### Punto 2: distribuzione empirica degli $m$-grammi, $m\geq1$."""


# stampa istogramma di frequenza delle lettere (caso m==1)
def plot_histogram_m1(sorted_counts):
    """
    Visualizza l'istogramma per m=1.
    """
    print("\n  --- Visualizzazione Istogramma m=1 ---")
    if len(sorted_counts) > 0:
        letters = list(sorted_counts.keys())
        counts = list(sorted_counts.values())

        plt.figure(figsize=(12, 6)) # Imposta le dimensioni del grafico
        plt.bar(letters, counts) # Crea il grafico a barre
        plt.title("Istogramma Frequenze Lettere (m=1)") # Aggiunge un titolo
        plt.xlabel("Lettera") # Aggiunge etichetta asse x
        plt.ylabel("Frequenza Assoluta") # Aggiunge etichetta asse y
        plt.grid(axis='y', linestyle='--', alpha=0.7) # Aggiunge una griglia leggera
        plt.show() # Mostra il grafico
    else:
        print("Nessun dato disponibile per creare l'istogramma.")


if N_total_letters > 0: # Assicuriamoci che il testo non sia vuoto

    # ok, testo non vuoto
    
    # Salviamo i risultati per la relazione finale
    risultati_analisi = []

    for m in [1, 2, 3, 4]: # Analizziamo per m=1,2,3,4
        print(f"\n--- Analisi m={m} ---")

        # --- Prerequisiti ---
        m_grams_list = get_m_grams(cleaned_text, m) # Estrae gli m-grammi
        N_total_m_grams = len(m_grams_list) # Conta il numero totale di m-grammi estratti

        if N_total_m_grams == 0:
            print(f"  Testo troppo corto per m={m}. Salto.")
            continue

        m_gram_counts = Counter(m_grams_list) # Conta le occorrenze di ogni m-gramma
        distribution_m = {
            m_gram: count / N_total_m_grams # Calcola la distribuzione empirica
            for m_gram, count in m_gram_counts.items()
        }

        # --- Punto 1: Istogramma (solo per m=1), completo ---
        if m == 1:
            print(f"  - Istogramma (frequenze assolute):")
            sorted_counts = dict(sorted(m_gram_counts.items())) # Ordina per lettera
            print(f"     {sorted_counts}") # Stampa le frequenze assolute
            plot_histogram_m1(sorted_counts) # Chiama la funzione per il plot


        # --- Punto 2: Distribuzione Empirica (illustrata) ---
        print(f"  - Distribuzione Empirica (Top 5 più frequenti):")
        for m_gram, count in m_gram_counts.most_common(5):
             print(f"     '{m_gram}': {count} volte (p = {distribution_m[m_gram]:.4f})")

        # --- Punto 3: IC ed Entropia ---
        ic_m = calculate_ic(distribution_m) # Calcola l'Indice di Coincidenza
        entropy_m = calculate_entropy(distribution_m) # Calcola l'Entropia

        print(f"  - Metriche di Analisi:")
        print(f"     Indice di Coincidenza (IC): {ic_m:.6f}") # Stampa l'IC calcolato

        if m == 1:
            entropy_per_letter = entropy_m # Per m=1, entropia per lettera è l'entropia stessa
            print(f"     Entropia (H): {entropy_m:.6f} bit per carattere")
        else:
            entropy_per_letter = entropy_m / m # Entropia per lettera
            print(f"     Entropia Totale (H): {entropy_m:.6f} bit per blocco")
            print(f"     Entropia per Lettera (H/m): {entropy_per_letter:.6f} bit/carattere")

        # Salviamo i dati per avere una eventuale tabella riassuntiva alla fine
        risultati_analisi.append({
            "m": m,
            "IC": ic_m,
            "H_totale": entropy_m,
            "H_per_lettera": entropy_per_letter
        })

else:
    print("Testo pulito è vuoto. Impossibile eseguire l'analisi.")