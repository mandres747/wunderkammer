/* Glasleger – das Probierfeld auf der Werbeseite.
   Kein Fremdcode, kein Abruf, kein Speichern. Ein Feld aus zwei Scheiben, so wie es
   im Spiel entsteht: Scheibe 1 liegt, Scheibe 2 lässt sich drehen und wenden, die
   Mischung darunter rechnet mit. Stimmt sie mit dem Ziel überein, ist das Feld fertig.

   Die Farben sind nicht gewählt, sondern gerechnet – genau wie in der App, die ihre
   Scheiben mit BlendMode.Multiply übereinanderlegt: Ein Lasurglas multipliziert.
   Gelb über Blau ergibt deshalb ein dunkles Grün und nicht irgendein Grün.

   Ohne JavaScript bleibt im HTML der gelöste Zustand stehen – dann ist das Feld
   ein Bild der Regel statt einer Aufgabe, und die Griffe bleiben verborgen. */
(function () {
  "use strict";
  var werkbank = document.querySelector("[data-werkbank]");
  if (!werkbank) return;

  var GRUND = [251, 250, 244];                                  // Glasgrund #FBFAF4
  var GRUNDFARBEN = { 1: [242, 206, 60], 2: [46, 111, 183], 4: [195, 58, 46] };  // Gelb, Blau, Rot

  function farbe(maske) {
    var c = GRUND.slice();
    [1, 2, 4].forEach(function (bit) {
      if (maske & bit) {
        var g = GRUNDFARBEN[bit];
        c = [0, 1, 2].map(function (i) { return Math.round(c[i] * g[i] / 255); });
      }
    });
    return "rgb(" + c.join(",") + ")";
  }

  var A = [1, 1, 0, 1];          // Scheibe 1: gelb, gelb, leer, gelb – sie liegt fest
  var ZIEL_B = [2, 4, 0, 0];     // Scheibe 2 in der Lage, die das Zielbild ergibt
  var namen = JSON.parse(werkbank.getAttribute("data-farbnamen"));

  // Eine Lage ist eine Anordnung der vier Mikro-Zellen: 0 = links oben, 1 = rechts
  // oben, 2 = links unten, 3 = rechts unten.
  function drehen(p) { return [p[2], p[0], p[3], p[1]]; }       // eine Vierteldrehung
  function wenden(p) { return [p[1], p[0], p[3], p[2]]; }       // an der Senkrechten

  // Startlage: gewendet und zweimal gedreht – drei Griffe vom Ziel entfernt.
  var B = drehen(drehen(wenden(ZIEL_B)));

  var felder = {};
  ["a", "b", "m", "z"].forEach(function (schluessel) {
    var scheibe = werkbank.querySelector('[data-scheibe="' + schluessel + '"]');
    felder[schluessel] = { scheibe: scheibe, zellen: scheibe.querySelectorAll(".zelle") };
  });
  var meldung = werkbank.querySelector("[data-meldung]");

  function zeichnen(schluessel, muster) {
    var feld = felder[schluessel];
    for (var i = 0; i < 4; i++) feld.zellen[i].style.background = farbe(muster[i]);
    feld.scheibe.setAttribute("aria-label",
      feld.scheibe.getAttribute("data-ansage") + ": " + muster.map(function (m) { return namen[m]; }).join(", "));
  }

  function auffrischen() {
    var mischung = A.map(function (m, i) { return m | B[i]; });
    var ziel = A.map(function (m, i) { return m | ZIEL_B[i]; });
    zeichnen("b", B);
    zeichnen("m", mischung);
    var fertig = mischung.every(function (m, i) { return m === ziel[i]; });
    felder.m.scheibe.classList.toggle("scheibe--fertig", fertig);
    meldung.textContent = werkbank.getAttribute(fertig ? "data-fertig" : "data-offen");
  }

  zeichnen("a", A);
  zeichnen("z", A.map(function (m, i) { return m | ZIEL_B[i]; }));
  auffrischen();

  werkbank.querySelectorAll("[data-griff]").forEach(function (knopf) {
    knopf.hidden = false;
    knopf.addEventListener("click", function () {
      B = knopf.getAttribute("data-griff") === "drehen" ? drehen(B) : wenden(B);
      auffrischen();
    });
  });
})();
