# BlackJackPy

Gioco di Blackjack per desktop realizzato in Python con Pygame. Il progetto
mostra un tavolo da gioco con carte grafiche, distribuisce una mano iniziale
al giocatore e al banco e permette di chiedere altre carte oppure fermarsi.

## Funzionalita

- Mazzo standard da 52 carte, mescolato all'inizio di ogni partita.
- Distribuzione iniziale di due carte al giocatore e due al banco.
- Prima carta del banco nascosta fino alla scelta di `Stand`.
- Animazione durante la distribuzione delle carte aggiuntive.
- Calcolo automatico del punteggio, inclusa la gestione dell'Asso come 1 o 11.
- Pesca automatica del banco fino a raggiungere almeno 17.
- Esito della mano: vittoria, sconfitta o pareggio.
- Pulsante per iniziare una nuova partita.

Non sono presenti puntate, fiches, gestione del denaro o una modalita
multiplayer.

## Requisiti

- Python 3.10 o successivo.
- Pygame.

## Installazione

Apri PowerShell nella directory del progetto e installa la dipendenza:

```powershell
python -m pip install pygame
```

Per un ambiente isolato, facoltativamente crea e attiva un virtual environment
prima dell'installazione:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install pygame
```

## Avvio

Rimani nella directory che contiene `game.pyw` e la cartella `images`, poi
esegui:

```powershell
python game.pyw
```

In alternativa, su Windows puoi avviare il gioco con un doppio clic su
`game.pyw`, se l'associazione dei file `.pyw` a Python e configurata.

E importante avviare il programma dalla directory del progetto: le immagini
sono caricate da percorsi relativi come `images\AH.png` e `images\table.jpg`.

## Come si gioca

1. Il giocatore e il banco ricevono due carte ciascuno; una carta del banco e
	coperta.
2. Seleziona `Hit` per aggiungere una carta alla mano del giocatore.
3. Se il punteggio supera 21, la mano termina con una sconfitta.
4. Seleziona `Stand` per fermarti e rivelare la carta coperta del banco.
5. Il banco pesca automaticamente fino a 17 o piu. Vince il punteggio piu
	alto senza superare 21.
6. Seleziona `Restart` per mescolare un nuovo mazzo e iniziare un'altra mano.

## Struttura del progetto

```text
BlackJackPy/
|-- game.pyw       # Logica del gioco e interfaccia Pygame
|-- images/        # Carte, retro delle carte e sfondo del tavolo
|-- README.md      # Documentazione del progetto
|-- LICENSE        # Licenza MIT
```

Le immagini delle carte usate dal programma devono mantenere i nomi e la
posizione attuali. Per ogni seme sono richiesti i valori da `2` a `10`, `J`,
`Q`, `K`, `A`, oltre a `back.png` e `table.jpg`.

## Licenza

Il progetto e distribuito con licenza MIT. Consulta [LICENSE](LICENSE) per il
testo completo.

