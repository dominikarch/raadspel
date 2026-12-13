# The 8 Cijferen tutorials: per tutorial the level it comes before, the example sum, and per step what the reken-maatje
# says (nl/pl/en/sk) and what happens on the board. Writes tut/tutorials.json (for the app) and is read by the
# voice maker (tut/voices.py). Numbers are written as digits: the voice says them properly and it costs less.
import json, pathlib
D = lambda n: {"d": n}
T = {
 "build": {"at": ["build", 0], "spec": {"build": 47}, "steps": [
   ({"nl": "Een getal bouw je uit tienen en enen.", "pl": "Liczbę budujesz z dziesiątek i jedności.", "en": "You build a number from tens and ones.", "sk": "Číslo postavíš z desiatok a jednotiek."}, []),
   ({"nl": "Bij 47 pak je 4 tienen…", "pl": "Dla 47 bierzesz 4 dziesiątki…", "en": "For 47 you take 4 tens…", "sk": "Pre 47 vezmeš 4 desiatky…"}, [{"b": [1, 4]}]),
   ({"nl": "…en 7 enen. Samen is dat 47!", "pl": "…i 7 jedności. Razem to 47!", "en": "…and 7 ones. Together that makes 47!", "sk": "…a 7 jednotiek. Spolu je to 47!"}, [{"b": [0, 7]}, {"check": 1}])]},
 "carry": {"at": ["add", 1], "spec": {"op": "+", "a": 38, "b": 47}, "steps": [
   ({"nl": "We beginnen altijd rechts, bij de enen.", "pl": "Zawsze zaczynamy od prawej, od jedności.", "en": "We always start on the right, with the ones.", "sk": "Vždy začíname vpravo, pri jednotkách."}, []),
   ({"nl": "8 plus 7 is 15. We schrijven de 5.", "pl": "8 plus 7 to 15. Piszemy 5.", "en": "8 plus 7 is 15. We write the 5.", "sk": "8 plus 7 je 15. Píšeme 5."}, [D(5)]),
   ({"nl": "De 1 is een tiental: die zetten we boven de tienen.", "pl": "Ta 1 to dziesiątka: piszemy ją nad dziesiątkami.", "en": "The 1 is a ten: we put it above the tens.", "sk": "Tá 1 je desiatka: dáme ju nad desiatky."}, [D(1)]),
   ({"nl": "3 plus 4 plus 1 is 8. Klaar: 85!", "pl": "3 plus 4 plus 1 to 8. Wynik: 85!", "en": "3 plus 4 plus 1 is 8. Done: 85!", "sk": "3 plus 4 plus 1 je 8. Hotovo: 85!"}, [D(8)])]},
 "borrow": {"at": ["sub", 1], "spec": {"op": "−", "a": 52, "b": 27}, "steps": [
   ({"nl": "Bij min begin je ook rechts.", "pl": "Przy odejmowaniu też zaczynasz od prawej.", "en": "With minus you also start on the right.", "sk": "Pri mínus tiež začínaš vpravo."}, []),
   ({"nl": "2 min 7 kan niet. We lenen een tiental van de 5.", "pl": "2 minus 7 się nie da. Pożyczamy dziesiątkę od 5.", "en": "2 minus 7 doesn't work. We borrow a ten from the 5.", "sk": "2 mínus 7 nejde. Požičiame si desiatku od 5."}, [{"borrow": 1}]),
   ({"nl": "Nu is het 12 min 7: dat is 5.", "pl": "Teraz 12 minus 7: to 5.", "en": "Now it's 12 minus 7: that's 5.", "sk": "Teraz je to 12 mínus 7: to je 5."}, [D(5)]),
   ({"nl": "De 5 werd een 4. 4 min 2 is 2. Klaar: 25!", "pl": "Z 5 zrobiło się 4. 4 minus 2 to 2. Wynik: 25!", "en": "The 5 became a 4. 4 minus 2 is 2. Done: 25!", "sk": "Z 5 je 4. 4 mínus 2 sú 2. Hotovo: 25!"}, [D(2)])]},
 "borrow0": {"at": ["sub", 3], "spec": {"op": "−", "a": 402, "b": 157}, "steps": [
   ({"nl": "2 min 7 kan niet, en ernaast staat een 0.", "pl": "2 minus 7 się nie da, a obok stoi 0.", "en": "2 minus 7 doesn't work, and next to it is a 0.", "sk": "2 mínus 7 nejde a vedľa je 0."}, []),
   ({"nl": "Dan lenen we van de 4. De 0 wordt 10, en meteen 9.", "pl": "Pożyczamy więc od 4. Z 0 robi się 10, a zaraz 9.", "en": "So we borrow from the 4. The 0 becomes 10, then 9.", "sk": "Požičiame si od 4. Z 0 je 10 a hneď 9."}, [{"borrow": 2}]),
   ({"nl": "12 min 7 is 5. 9 min 5 is 4.", "pl": "12 minus 7 to 5. 9 minus 5 to 4.", "en": "12 minus 7 is 5. 9 minus 5 is 4.", "sk": "12 mínus 7 je 5. 9 mínus 5 sú 4."}, [D(5), D(4)]),
   ({"nl": "3 min 1 is 2. Klaar: 245!", "pl": "3 minus 1 to 2. Wynik: 245!", "en": "3 minus 1 is 2. Done: 245!", "sk": "3 mínus 1 sú 2. Hotovo: 245!"}, [D(2)])]},
 "times": {"at": ["mul", 0], "spec": {"op": "×", "a": 46, "b": 3}, "steps": [
   ({"nl": "Bij keer begin je ook rechts. 3 keer 6 is 18.", "pl": "Przy mnożeniu też zaczynasz od prawej. 3 razy 6 to 18.", "en": "With times you also start on the right. 3 times 6 is 18.", "sk": "Pri násobení tiež začínaš vpravo. 3 krát 6 je 18."}, []),
   ({"nl": "Schrijf de 8 en onthoud de 1.", "pl": "Piszemy 8, a 1 przenosimy.", "en": "Write the 8 and carry the 1.", "sk": "Píšeme 8 a 1 prenesieme."}, [D(8), D(1)]),
   ({"nl": "3 keer 4 is 12, plus 1 is 13.", "pl": "3 razy 4 to 12, plus 1 to 13.", "en": "3 times 4 is 12, plus 1 is 13.", "sk": "3 krát 4 je 12, plus 1 je 13."}, []),
   ({"nl": "Schrijf 3, en de 1 ervoor. Klaar: 138!", "pl": "Piszemy 3, a 1 przed nią. Wynik: 138!", "en": "Write 3, and the 1 in front. Done: 138!", "sk": "Píšeme 3 a 1 pred ňu. Hotovo: 138!"}, [D(3), D(1)])]},
 "rows": {"at": ["mul", 4], "spec": {"op": "×", "a": 23, "b": 14}, "steps": [
   ({"nl": "Eerst keer de 4: 4 keer 23 is 92.", "pl": "Najpierw razy 4: 4 razy 23 to 92.", "en": "First times the 4: 4 times 23 is 92.", "sk": "Najprv krát 4: 4 krát 23 je 92."}, [D(2), D(1), D(9)]),
   ({"nl": "Dan de 1. Die staat bij de tienen, dus eerst een 0.", "pl": "Potem 1. Stoi przy dziesiątkach, więc najpierw 0.", "en": "Then the 1. It's with the tens, so first a 0.", "sk": "Potom 1. Je pri desiatkach, preto najprv 0."}, [D(0)]),
   ({"nl": "1 keer 23 is 23.", "pl": "1 razy 23 to 23.", "en": "1 times 23 is 23.", "sk": "1 krát 23 je 23."}, [D(3), D(2)]),
   ({"nl": "Tel de rijen op: 92 plus 230 is 322!", "pl": "Dodaj wiersze: 92 plus 230 to 322!", "en": "Add the rows: 92 plus 230 is 322!", "sk": "Sčítaj riadky: 92 plus 230 je 322!"}, [D(2), D(2), D(1), D(3)])]},
 "happen": {"at": ["div", 0], "spec": {"div": "happen", "a": 96, "d": 4}, "steps": [
   ({"nl": "Delen is eerlijk verdelen. Hoe vaak past 4 in 96?", "pl": "Dzielenie to sprawiedliwe rozdzielanie. Ile razy 4 mieści się w 96?", "en": "Dividing is sharing fairly. How many times does 4 go into 96?", "sk": "Delenie je spravodlivé rozdeľovanie. Koľkokrát sa 4 zmestí do 96?"}, []),
   ({"nl": "Een grote hap: 20 keer 4 is 80. Er blijft 16 over.", "pl": "Duży kawałek: 20 razy 4 to 80. Zostaje 16.", "en": "A big chunk: 20 times 4 is 80. 16 is left.", "sk": "Veľký kúsok: 20 krát 4 je 80. Zostane 16."}, [{"bite": 20}, {"type": 80}, {"type": 16}]),
   ({"nl": "Nog een hap: 4 keer 4 is 16. Er blijft niets over.", "pl": "Jeszcze kawałek: 4 razy 4 to 16. Nic nie zostaje.", "en": "One more chunk: 4 times 4 is 16. Nothing is left.", "sk": "Ešte kúsok: 4 krát 4 je 16. Nič nezostane."}, [{"bite": 4}, {"type": 16}, {"type": 0}]),
   ({"nl": "Tel de happen op: 20 plus 4 is 24!", "pl": "Dodaj kawałki: 20 plus 4 to 24!", "en": "Add up the chunks: 20 plus 4 is 24!", "sk": "Sčítaj kúsky: 20 plus 4 je 24!"}, [{"type": 24}])]},
 "staart": {"at": ["div", 3], "spec": {"div": "staart", "a": 174, "d": 3}, "steps": [
   ({"nl": "Hoe vaak past 3 in 17? 5 keer.", "pl": "Ile razy 3 mieści się w 17? 5 razy.", "en": "How many times does 3 go into 17? 5 times.", "sk": "Koľkokrát sa 3 zmestí do 17? 5-krát."}, [D(5)]),
   ({"nl": "5 keer 3 is 15. 17 min 15 is 2.", "pl": "5 razy 3 to 15. 17 minus 15 to 2.", "en": "5 times 3 is 15. 17 minus 15 is 2.", "sk": "5 krát 3 je 15. 17 mínus 15 sú 2."}, [{"type": 15}, {"type": 2}]),
   ({"nl": "Haal de 4 naar beneden: dan heb je 24.", "pl": "Sprowadź 4 w dół: masz 24.", "en": "Bring the 4 down: now you have 24.", "sk": "Zvez 4 dole: máš 24."}, [{"down": 1}]),
   ({"nl": "3 past 8 keer in 24. Klaar: 58!", "pl": "3 mieści się 8 razy w 24. Wynik: 58!", "en": "3 goes into 24 8 times. Done: 58!", "sk": "3 sa zmestí 8-krát do 24. Hotovo: 58!"}, [D(8), {"type": 24}, {"type": 0}])]},
}
out = {k: {"at": v["at"], "spec": v["spec"], "steps": [{"t": t, "a": a} for t, a in v["steps"]]} for k, v in T.items()}
here = pathlib.Path(__file__).parent
(here / "tutorials.json").write_text(json.dumps(out, ensure_ascii=False))
chars = {L: sum(len(s["t"][L]) for v in out.values() for s in v["steps"]) for L in ("nl", "pl", "en", "sk")}
print("characters per voice per language:", chars, "total for 6 voices:", 6 * sum(chars.values()))
