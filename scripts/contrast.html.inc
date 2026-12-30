<aside class="lesson-exercise" id="contrast" aria-labelledby="titlu-contrast">
  <span class="eyebrow">Simulare pe desen</span>
  <h3 id="titlu-contrast">Când îți sare golul în ochi?</h3>
  <p>Privește spațiul dintre cele două grupuri de fire. Încearcă întâi o nuanță mai închisă, apoi vezi ce se întâmplă dacă pun culoare doar în gol.</p>
  <fieldset class="gap-demo">
    <legend>Cum aplic vopseaua</legend>
    <input id="initial" type="radio" name="densitate" checked>
    <label for="initial">Inițial</label>
    <input id="inchis" type="radio" name="densitate">
    <label for="inchis">Mai închis</label>
    <input id="local" type="radio" name="densitate">
    <label for="local">Doar în gol</label>
    <svg viewBox="0 0 480 156" aria-hidden="true" fill="currentColor">
      <defs>
        <path id="fire-dese" d="M0 104Q12 63 58 26Q19 63 4 105Z M4 99Q25 54 62 32Q24 62 7 100Z M8 108Q29 68 74 40Q30 74 12 109Z M11 90Q24 54 64 19Q26 57 14 92Z M15 105Q33 69 65 54Q31 75 19 107Z M18 98Q35 59 78 28Q38 62 20 99Z"/>
      </defs>
      <rect width="480" height="156" rx="8" fill="#f3d9c4"/>
      <g class="gap-hairs">
        <use href="#fire-dese" x="14" y="30"/>
        <use href="#fire-dese" x="35" y="23"/>
        <use href="#fire-dese" x="54" y="18"/>
        <use href="#fire-dese" x="75" y="14"/>
        <use href="#fire-dese" x="97" y="10"/>
        <use href="#fire-dese" x="119" y="8"/>
        <use href="#fire-dese" x="141" y="5"/>
        <use href="#fire-dese" x="161" y="3"/>
        <use href="#fire-dese" x="234" y="2"/>
        <use href="#fire-dese" x="257" y="4"/>
        <use href="#fire-dese" x="278" y="6"/>
        <use href="#fire-dese" x="301" y="10"/>
        <use href="#fire-dese" x="325" y="15"/>
        <use href="#fire-dese" x="347" y="19"/>
        <use href="#fire-dese" x="369" y="24"/>
        <use href="#fire-dese" x="389" y="32"/>
      </g>
      <path class="gap-fill" d="M184 105Q205 60 245 32Q207 64 188 106Z M193 97Q211 54 254 26Q215 56 196 98Z M199 108Q218 63 261 39Q221 67 203 107Z M209 100Q226 61 268 27Q229 64 212 101Z M218 106Q237 63 274 42Q238 69 222 107Z M227 94Q243 55 281 32Q245 60 230 96Z"/>
    </svg>
    <div aria-live="polite">
      <p class="gap-start">La mijloc se vede o fâșie de piele. Urmărește cât de lată e.</p>
      <p class="gap-more">Am închis culoarea firelor. Spațiul e la fel de lat, dar acum se vede mai bine unde se întrerupe sprânceana.</p>
      <p class="gap-local">Am păstrat nuanța firelor și am trasat câteva linii fine în gol. Mai vezi piele printre ele, la fel ca în jur.</p>
    </div>
  </fieldset>
</aside>
