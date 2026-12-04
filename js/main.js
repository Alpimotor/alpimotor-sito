// Alpimotor - script del sito (menu mobile, anno nel footer, modulo prenotazione)
{
  // menu su telefono
  const btn = document.querySelector('.hamburger');
  const nav = document.querySelector('nav.menu');
  if (btn && nav) {
    btn.addEventListener('click', () => {
      const aperto = nav.classList.toggle('aperto');
      btn.setAttribute('aria-expanded', aperto ? 'true' : 'false');
    });
  }

  // vetrina usato: frecce per far scorrere le schede (su telefono si scorre col dito)
  document.querySelectorAll('.carosello').forEach(lista => {
    const frecce = lista.parentElement.querySelectorAll('.freccia');
    const passo = () => (lista.querySelector('.auto')?.offsetWidth || 300) + 18;
    const aggiorna = () => {
      const fine = lista.scrollWidth - lista.clientWidth - 4;
      frecce.forEach(f => { f.disabled = f.dataset.dir < 0 ? lista.scrollLeft <= 4 : lista.scrollLeft >= fine; });
    };
    frecce.forEach(f => f.addEventListener('click', () => lista.scrollBy({ left: f.dataset.dir * passo(), behavior: 'smooth' })));
    lista.addEventListener('scroll', aggiorna, { passive: true });
    window.addEventListener('resize', aggiorna);
    aggiorna();
  });

  // video della Home: parte da solo, muto e in loop. Non si carica per chi ha chiesto
  // meno animazioni, ha il risparmio dati attivo o una connessione lenta: resta la foto.
  const video = document.querySelector('.video-hero');
  if (video) {
    const conn = navigator.connection || {};
    const lento = conn.saveData || /(^|-)2g|3g/.test(conn.effectiveType || '');
    const menoMoto = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    if (lento || menoMoto) {
      video.remove();
    } else {
      const tasto = document.querySelector('.video-pausa');
      video.src = video.dataset.src;
      video.muted = true;
      video.addEventListener('playing', () => { video.classList.add('attivo'); if (tasto) tasto.hidden = false; });
      const p = video.play();
      if (p && p.catch) p.catch(() => video.remove());
      if (tasto) tasto.addEventListener('click', () => {
        if (video.paused) { video.play(); tasto.textContent = 'Pausa'; tasto.setAttribute('aria-label', 'Metti in pausa il video'); }
        else { video.pause(); tasto.textContent = 'Play'; tasto.setAttribute('aria-label', 'Riprendi il video'); }
      });
    }
  }

  // anno corrente nel copyright, così non va più aggiornato a mano
  document.querySelectorAll('.anno').forEach(el => { el.textContent = new Date().getFullYear(); });

  // modulo prenotazione: prepara una email già compilata (nessun server, nessun costo)
  const form = document.querySelector('form.prenota');
  if (form) {
    form.addEventListener('submit', e => {
      e.preventDefault();
      const d = new FormData(form);
      const v = k => (d.get(k) || '').toString().trim();
      const corpo = [
        'Richiesta: ' + v('servizio'),
        'Nome: ' + v('nome'),
        'Telefono: ' + v('telefono'),
        'Auto e targa: ' + v('auto'),
        'Giorno preferito: ' + v('giorno'),
        '',
        v('note')
      ].join('\n');
      const oggetto = 'Prenotazione ' + v('servizio') + ' - ' + v('nome');
      const a = form.dataset.email;
      window.location.href = 'mailto:' + a + '?subject=' + encodeURIComponent(oggetto) + '&body=' + encodeURIComponent(corpo);
      const ok = form.querySelector('.esito');
      if (ok) ok.hidden = false;
    });
  }
}
