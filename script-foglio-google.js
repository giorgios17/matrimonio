/**
 * Conferme matrimonio Giorgio & Martina
 * @OnlyCurrentDoc
 *
 * 1) Esegui "prepara" una volta.  2) Distribuisci come app web.
 */
const COLONNE = ['Data', 'Nome e cognome', 'Presenza', 'Menù', 'Risposta inviata da', 'Allergie o note', 'Stato', 'Controllo'];

function prepara() {
  const file = SpreadsheetApp.getActiveSpreadsheet();
  const r = file.getSheetByName('Risposte') || file.insertSheet('Risposte');
  if (r.getLastRow() === 0) r.appendRow(COLONNE);
  r.setFrozenRows(1);
  r.getRange(1, 1, 1, COLONNE.length).setFontWeight('bold').setBackground('#f2a0b5');

  const t = file.getSheetByName('Riepilogo') || file.insertSheet('Riepilogo');
  const conta = (presenza, menu) => '=COUNTIFS(Risposte!C:C;"' + presenza + '";Risposte!G:G;"Attiva"' +
    (menu ? ';Risposte!D:D;"' + menu + '"' : '') + ')';
  [['Confermati', conta('Confermato')], ['di cui adulti', conta('Confermato', 'Adulti')],
   ['di cui bambini', conta('Confermato', 'Bambini')], ['Non vengono', conta('Cancellato')]]
    .forEach((v, i) => { t.getRange(i + 1, 1).setValue(v[0]); t.getRange(i + 1, 2).setFormula(v[1]); });
  t.getRange(1, 1, 4, 2).setFontWeight('bold');
}

function doPost(e) {
  const blocco = LockService.getScriptLock();
  try {
    blocco.waitLock(20000);
    const d = JSON.parse(e.postData.contents);
    const persone = (Array.isArray(d.persone) ? d.persone : []).slice(0, 10)
      .map(p => ({ nome: pulisci(p.nome, 80), bambino: p.bambino === true })).filter(p => p.nome);
    if (!persone.length) return risposta(false);

    const foglio = SpreadsheetApp.getActiveSpreadsheet().getSheetByName('Risposte');
    const vecchie = foglio.getDataRange().getValues();
    const chi = persone[0].nome, note = pulisci(d.note, 500), viene = d.viene === true;

    persone.forEach(p => {
      let controllo = '';
      vecchie.forEach((riga, i) => {
        if (i === 0 || riga[6] !== 'Attiva' || uguale(riga[1]) !== uguale(p.nome)) return;
        // Stessa persona che risponde di nuovo: vale l'ultima risposta, la vecchia resta visibile.
        if (uguale(riga[4]) === uguale(chi)) foglio.getRange(i + 1, 7).setValue('Sostituita');
        else controllo = 'Nome già presente alla riga ' + (i + 1);
      });
      foglio.appendRow([new Date(), p.nome, viene ? 'Confermato' : 'Cancellato',
        viene ? (p.bambino ? 'Bambini' : 'Adulti') : '', chi, p === persone[0] ? note : '', 'Attiva', controllo]);
    });
    SpreadsheetApp.flush();
    return risposta(true);
  } catch (errore) {
    console.error(errore);
    return risposta(false);
  } finally {
    blocco.releaseLock();
  }
}

function doGet() { return ContentService.createTextOutput('Il modulo delle conferme è attivo.'); }

function risposta(ok) {
  return ContentService.createTextOutput(JSON.stringify({ ok: ok })).setMimeType(ContentService.MimeType.JSON);
}
function uguale(s) { return String(s).trim().toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/\s+/g, ' '); }
// Evita che un testo che inizia con = venga eseguito come formula.
function pulisci(s, max) { return String(s == null ? '' : s).trim().replace(/^[=+\-@\s]+/, '').slice(0, max); }
