/* Instant date booking, beside the existing WhatsApp route.
   Loaded only with ?booking=preview until it has been reviewed.
   The WhatsApp link stays untouched: this adds a second, optional door. */
(function () {
  var qs = new URLSearchParams(location.search);
  if (qs.get('booking') !== 'preview') return;
  var API = qs.get('bookapi') || 'https://ewd-visits.touroperator256.workers.dev';
  var host = document.querySelector('[data-cal]');
  if (!host) return;
  var L = (document.documentElement.lang || 'en').slice(0, 2);
  var T = {
    en: {cta:'Confirm this date now', name:'Your name', phone:'WhatsApp number', group:'People',
         send:'Confirm booking', busy:'Holding your date...', ok:'Your date is held. Reference ',
         next:'We will message you on WhatsApp to confirm the details. Nothing to pay now: you pay after the trip.',
         taken:'That date has just been taken. Please choose another one.', bad:'We could not hold the date. Message us on WhatsApp instead.',
         pick:'Choose a date first.', fill:'Please add your name and WhatsApp number.'},
    de: {cta:'Diesen Termin jetzt bestätigen', name:'Ihr Name', phone:'WhatsApp-Nummer', group:'Personen',
         send:'Buchung bestätigen', busy:'Termin wird reserviert...', ok:'Ihr Termin ist reserviert. Referenz ',
         next:'Wir melden uns per WhatsApp, um die Details zu bestätigen. Jetzt nichts zahlen: Zahlung nach der Reise.',
         taken:'Dieser Termin wurde gerade vergeben. Bitte wählen Sie einen anderen.', bad:'Wir konnten den Termin nicht reservieren. Schreiben Sie uns auf WhatsApp.',
         pick:'Bitte zuerst ein Datum wählen.', fill:'Bitte Name und WhatsApp-Nummer ergänzen.'},
    ar: {cta:'أكد هذا التاريخ الآن', name:'اسمك', phone:'رقم واتساب', group:'عدد الأشخاص',
         send:'تأكيد الحجز', busy:'جارٍ حجز تاريخك...', ok:'تم حجز تاريخك. رقم الحجز ',
         next:'سنراسلك على واتساب لتأكيد التفاصيل. لا تدفع شيئًا الآن: الدفع بعد الرحلة.',
         taken:'تم حجز هذا التاريخ للتو. اختر تاريخًا آخر.', bad:'تعذّر حجز التاريخ. راسلنا على واتساب.',
         pick:'اختر تاريخًا أولًا.', fill:'أضف اسمك ورقم واتساب.'}
  };
  var t = T[L] || T.en;

  /* grey out dates already held, in every month the guest pages to: hand the list to the
     calendar so its own render applies it, and mark whatever is on screen right now */
  fetch(API + '/booked?from=' + new Date().toISOString().slice(0,10) + '&to=' + new Date(Date.now()+400*864e5).toISOString().slice(0,10), {cache:'no-store'})
    .then(function (r) { return r.json(); })
    .then(function (j) {
      var list = j.dates || [];
      if (window.ewdCalBlock) { window.ewdCalBlock(list); return; }
      list.forEach(function (d) {
        var b = host.querySelector('.cal-day[data-date="' + d + '"]');
        if (b) { b.disabled = true; b.classList.remove('cal-free'); b.className += ' cal-taken'; }
      });
    }).catch(function () {});

  var statusEl = host.querySelector('[data-cal-status]');
  var chosen = null;
  host.addEventListener('click', function (e) {
    var b = e.target.closest && e.target.closest('.cal-day');
    if (b && !b.disabled) chosen = b.getAttribute('data-date');
  });

  var wrap = document.createElement('div');
  wrap.className = 'ewd-book';
  wrap.style.cssText = 'margin-top:12px;padding:12px;border:1px solid rgba(43,28,16,.18);border-radius:10px;background:rgba(255,255,255,.6)';
  wrap.innerHTML =
    '<button type="button" class="btn btn-wa ewd-book-open" style="width:100%;background:#1faa55;border-color:#1faa55;color:#fff">' + t.cta + '</button>' +
    '<div class="ewd-book-form" hidden style="margin-top:10px">' +
      '<label style="display:block;font-size:.85rem;font-weight:600;margin-bottom:6px">' + t.name +
      '<input type="text" class="ewd-b-name" autocomplete="name" style="width:100%;padding:9px;margin-top:4px;border:1px solid rgba(43,28,16,.25);border-radius:8px"></label>' +
      '<label style="display:block;font-size:.85rem;font-weight:600;margin-bottom:6px">' + t.phone +
      '<input type="tel" class="ewd-b-phone" autocomplete="tel" style="width:100%;padding:9px;margin-top:4px;border:1px solid rgba(43,28,16,.25);border-radius:8px"></label>' +
      '<label style="display:block;font-size:.85rem;font-weight:600;margin-bottom:6px">' + t.group +
      '<select class="ewd-b-group" style="width:100%;padding:9px;margin-top:4px;border:1px solid rgba(43,28,16,.25);border-radius:8px">' +
      '<option>1</option><option selected>2</option><option>3</option><option>4</option><option>5</option><option>6</option><option>7</option><option>8</option><option>9</option><option>10</option></select></label>' +
      '<button type="button" class="btn btn-wa ewd-b-go" style="width:100%;margin-top:6px;background:#1faa55;border-color:#1faa55;color:#fff">' + t.send + '</button>' +
      '<p class="ewd-b-msg" role="status" style="margin:10px 0 0;font-size:.9rem"></p>' +
    '</div>';
  host.appendChild(wrap);

  var form = wrap.querySelector('.ewd-book-form'), msg = wrap.querySelector('.ewd-b-msg');
  wrap.querySelector('.ewd-book-open').addEventListener('click', function () {
    if (!chosen) { msg.textContent = t.pick; form.hidden = false; return; }
    form.hidden = false;
  });
  wrap.querySelector('.ewd-b-go').addEventListener('click', function () {
    if (!chosen) { msg.textContent = t.pick; return; }
    var name = wrap.querySelector('.ewd-b-name').value.trim();
    var phone = wrap.querySelector('.ewd-b-phone').value.trim();
    var group = parseInt(wrap.querySelector('.ewd-b-group').value, 10) || 1;
    if (!name || !phone) { msg.textContent = t.fill; return; }
    msg.textContent = t.busy;
    fetch(API + '/book', {method:'POST', headers:{'Content-Type':'application/json'},
      body: JSON.stringify({date: chosen, name: name, phone: phone, group: group, locale: L})})
      .then(function (r) {
        if (r.status === 200) return r.json().then(function (j) {
          msg.innerHTML = '<b>' + t.ok + j.ref + '</b><br>' + t.next;
          form.querySelector('.ewd-b-go').disabled = true;
        });
        if (r.status === 409) { msg.textContent = t.taken; chosen = null; }
        else msg.textContent = t.bad;
      })
      .catch(function () { msg.textContent = t.bad; });
  });
})();
