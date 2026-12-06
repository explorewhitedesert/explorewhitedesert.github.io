/* EWD departure dates: the "Departure dates" section on the 3-day programme pages.
   Fill EWD_DEPARTURES with confirmed departures and the section renders itself and unhides.
   An empty list keeps the section hidden.

   Shape: { start: '2026-12-20', end: '2026-12-22', note: 'Optional line, e.g. Gara Cave permit confirmed' }
   Only dates Kareem has confirmed. Never invent a departure: a listed date is a promise to run the trip. */
window.EWD_DEPARTURES = [];

(function () {
  var sec = document.getElementById('departures');
  if (!sec) return;
  var list = (window.EWD_DEPARTURES || []).filter(function (d) { return d && d.start; });
  if (!list.length) return;
  var box = document.getElementById('depGrid');
  if (!box) return;
  var months = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'];
  function fmt(iso) {
    var p = String(iso).split('-'), y = +p[0], m = +p[1], d = +p[2];
    if (!y || !m || !d) return String(iso);
    return d + ' ' + months[m - 1] + ' ' + y;
  }
  list.forEach(function (dep) {
    var row = document.createElement('div');
    row.className = 'dep-row';
    var when = document.createElement('div');
    when.className = 'dep-when';
    when.textContent = dep.end ? fmt(dep.start) + ' to ' + fmt(dep.end) : fmt(dep.start);
    row.appendChild(when);
    if (dep.note) {
      var n = document.createElement('div');
      n.className = 'dep-note';
      n.textContent = dep.note;
      row.appendChild(n);
    }
    var a = document.createElement('a');
    a.className = 'btn';
    a.href = 'https://wa.me/201278220004?text=' + encodeURIComponent('Hi! I would like the 3-day White Desert trip departing ' + fmt(dep.start) + '.');
    a.target = '_blank';
    a.rel = 'noopener';
    a.textContent = 'Reserve this date';
    row.appendChild(a);
    box.appendChild(row);
  });
  sec.hidden = false;
  sec.style.display = '';
})();
