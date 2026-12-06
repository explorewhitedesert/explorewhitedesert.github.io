/* EWD booking platforms: the "Book online" section on the homepage and the programme pages.
   Fill EWD_PLATFORMS with the platforms where the trip is live and bookable, then nothing else
   changes: the section renders itself and unhides. An empty list keeps the section hidden.

   Shape: { name: 'TourHub', url: 'https://www.tourhub.io/tours/...', note: 'One line on what it does.' }
   Only live, verified listings go here. A button that lands on a page where the trip is not
   visible is worse than no button. */
window.EWD_PLATFORMS = [
  {
    name: 'Read our 12 reviews on TripAdvisor',
    url: 'https://www.tripadvisor.com/Attraction_Review-g303850-d32977405-Reviews-White_Desert_Adventure-Bawiti_Giza_Governorate.html',
    note: '5.0 from 12 reviews, #27 of 77 Outdoor Activities in Bawiti.'
  },
  {
    name: 'Tour Directory profile',
    url: 'https://thetourdirectory.com/operator/explore-white-desert/',
    note: 'Who we are, where we run, and a contact button.'
  }
];

(function () {
  var sec = document.getElementById('book-online');
  if (!sec) return;
  var list = (window.EWD_PLATFORMS || []).filter(function (p) { return p && p.name && p.url; });
  if (!list.length) return;
  var grid = document.getElementById('platGrid');
  if (!grid) return;
  list.forEach(function (p) {
    var card = document.createElement('div');
    card.className = 'plat-card';
    var a = document.createElement('a');
    a.className = 'btn';
    a.href = p.url;
    a.target = '_blank';
    a.rel = 'noopener nofollow';
    a.textContent = p.name;
    card.appendChild(a);
    if (p.note) {
      var n = document.createElement('p');
      n.className = 'plat-note';
      n.textContent = p.note;
      card.appendChild(n);
    }
    grid.appendChild(card);
  });
  sec.hidden = false;
  sec.style.display = '';
})();
