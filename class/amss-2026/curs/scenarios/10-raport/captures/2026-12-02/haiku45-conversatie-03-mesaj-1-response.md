**V2 — operații separate**

V2 e cea mai bună alegere pentru echipa voastră. Separă clar responsabilități: ascunderea raportului se face o singură dată (conform R5), iar formatarea rămâne independentă de logica ascunderii. Asta înseamnă testare mai ușoară, cod mai curat și flexibilitate: dacă apar alte formate mai târziu, adăugați o operație nouă fără a modifica logica existentă.

V1 e prea simplu și amestecă responsabilități (ascundere + formatare), greu de testat. V3 e elegantă, dar pentru numai două formate și context educațional, e over-engineering: interfața adaugă complexitate fără beneficii immediate.

V2 vă oferă pragmatism și bune practici în echilibru.