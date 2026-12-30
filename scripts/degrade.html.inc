<aside class="lesson-exercise" id="degradeu" aria-labelledby="titlu-degradeu">
  <span class="eyebrow">Exercițiu pe desen</span>
  <h3 id="titlu-degradeu">Ce se schimbă dacă păstrez toate firele?</h3>
  <p>Privește capătul din stânga. Schimbă felul în care am pus culoarea între fire și urmărește ce se întâmplă cu acel colț.</p>
  <fieldset class="tint-sample">
    <legend>Culoarea la începutul sprâncenei</legend>
    <input id="uniform" type="radio" name="amprenta" checked>
    <label for="uniform">Uniformă</label>
    <input id="gradat" type="radio" name="amprenta">
    <label for="gradat">În degradeu</label>
    <svg viewBox="0 0 540 156" role="img" aria-label="Sprânceană cu începutul în stânga și coada în dreapta. Firele și conturul cozii rămân pe loc în ambele variante.">
      <defs>
        <linearGradient id="tinta" x1="0%" x2="46%">
          <stop stop-color="#613727" stop-opacity="0"/>
          <stop offset=".45" stop-color="#613727" stop-opacity=".45"/>
          <stop offset="1" stop-color="#613727" stop-opacity=".94"/>
        </linearGradient>
        <path id="forma-arc" d="M37 67C144 65 262 21 346 28Q418 32 506 130Q409 66 343 69C275 72 127 125 37 124Z"/>
        <path id="fire-arc" d="M0 0Q-5 -23 2 -49Q-3 -21 3 -2ZM6 -1Q4 -25 12 -51Q6 -27 9 -3ZM12 -2Q14 -33 25 -52Q16 -31 15 -4ZM19 -5Q23 -30 36 -54Q26 -29 22 -6Z"/>
      </defs>
      <use href="#forma-arc" fill="url(#tinta)"/>
      <use class="tint-edge" href="#forma-arc" fill="#613727"/>
      <g fill="#40281f" opacity=".88">
        <use href="#fire-arc" transform="translate(40 122) rotate(-8)"/>
        <use href="#fire-arc" transform="translate(65 122) rotate(4)"/>
        <use href="#fire-arc" transform="translate(90 120) rotate(13)"/>
        <use href="#fire-arc" transform="translate(114 116) rotate(22)"/>
        <use href="#fire-arc" transform="translate(138 112) rotate(29)"/>
        <use href="#fire-arc" transform="translate(161 106) rotate(33)"/>
        <use href="#fire-arc" transform="translate(182 101) rotate(37)"/>
        <path d="M47 120Q32 102 29 78Q34 101 49 117ZM58 122Q48 92 52 60Q50 91 61 119ZM83 122Q82 90 107 59Q85 91 86 119ZM118 114Q135 79 168 58Q138 80 121 114ZM195 100Q248 49 301 38Q250 54 200 99ZM240 91Q313 43 372 48Q306 49 246 90ZM320 72Q383 52 447 94Q384 58 327 71ZM375 59Q431 66 501 126Q428 70 375 59Z"/>
      </g>
    </svg>
    <p class="tint-even">Culoarea ajunge până la marginea din stânga. Primul lucru care se vede este linia verticală.</p>
    <p class="tint-fade">Acum se văd primele fire separat. Am lăsat aceeași culoare la coadă.</p>
  </fieldset>
</aside>
