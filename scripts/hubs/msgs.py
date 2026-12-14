# -*- coding: utf-8 -*-
"""Two more per-language strings the hubs need: the subheading over the dated
departures, and the WhatsApp opening message (same shape the site already uses
in every language)."""

DATES_HEADING = {
 'en': 'Dates that matter', 'de': 'Termine, die zählen', 'fr': 'Les dates qui comptent',
 'es': 'Fechas que importan', 'it': 'Date che contano', 'pt': 'Datas que contam',
 'nl': 'Data die tellen', 'ar': 'تواريخ تهمك', 'ru': 'Важные даты',
 'pl': 'Daty, które mają znaczenie', 'sv': 'Datum som betyder något',
 'da': 'Datoer der betyder noget', 'cs': 'Termíny, na kterých záleží',
 'tr': 'Önemli tarihler', 'ja': '記念日の旅', 'ko': '기념일 여행', 'zh': '重要的日子',
}

WA = {
 'en': 'Hello! I was reading "%s" on explorewhitedesert.com and I would like to ask about dates and the price.',
 'de': 'Hallo! Ich habe die Seite "%s" auf explorewhitedesert.com gelesen und möchte nach Terminen und Preis fragen.',
 'fr': "Bonjour ! J'ai lu la page « %s » sur explorewhitedesert.com et je voudrais demander les dates et le prix.",
 'es': '¡Hola! He leído la página "%s" en explorewhitedesert.com y quisiera preguntar por las fechas y el precio.',
 'it': 'Ciao! Ho letto la pagina "%s" su explorewhitedesert.com e vorrei chiedere le date e il prezzo.',
 'pt': 'Olá! Li a página "%s" em explorewhitedesert.com e gostaria de perguntar as datas e o preço.',
 'nl': 'Hallo! Ik heb de pagina "%s" op explorewhitedesert.com gelezen en wil graag de data en de prijs vragen.',
 'ar': 'مرحبًا! قرأت صفحة "%s" على explorewhitedesert.com وأريد أن أسأل عن التواريخ والسعر.',
 'ru': 'Здравствуйте! Я прочитал страницу "%s" на explorewhitedesert.com и хочу спросить о датах и цене.',
 'pl': 'Dzień dobry! Przeczytałem stronę "%s" na explorewhitedesert.com i chciałbym zapytać o terminy i cenę.',
 'sv': 'Hej! Jag har läst sidan "%s" på explorewhitedesert.com och vill fråga om datum och pris.',
 'da': 'Hej! Jeg har læst siden "%s" på explorewhitedesert.com og vil gerne spørge om datoer og pris.',
 'cs': 'Dobrý den! Přečetl jsem stránku "%s" na explorewhitedesert.com a chtěl bych se zeptat na termíny a cenu.',
 'tr': 'Merhaba! explorewhitedesert.com sitesinde "%s" sayfasını okudum ve tarihler ile fiyatı sormak istiyorum.',
 'ja': 'こんにちは。「%s」のページ（explorewhitedesert.com）を読みました。日程と料金について伺いたいです。',
 'ko': '안녕하세요! explorewhitedesert.com의 "%s" 페이지를 읽었고 날짜와 가격을 문의하고 싶습니다.',
 'zh': '您好！我看了 explorewhitedesert.com 上的“%s”页面，想询问日期和价格。',
}

NO_MATCH = {
 'en': 'No trips match this combination.', 'de': 'Keine Reise passt zu dieser Kombination.',
 'fr': 'Aucun voyage ne correspond à cette combinaison.', 'es': 'Ningún viaje coincide con esta combinación.',
 'it': 'Nessun viaggio corrisponde a questa combinazione.', 'pt': 'Nenhuma viagem corresponde a esta combinação.',
 'nl': 'Geen reis past bij deze combinatie.', 'ar': 'لا توجد رحلة تطابق هذا الاختيار.',
 'ru': 'Нет поездок с таким набором.', 'pl': 'Żaden wyjazd nie pasuje do tego wyboru.',
 'sv': 'Ingen resa matchar det här urvalet.', 'da': 'Ingen tur passer til dette valg.',
 'cs': 'Žádný zájezd tomuto výběru neodpovídá.', 'tr': 'Bu seçime uyan tur yok.',
 'ja': 'この条件に合うツアーはありません。', 'ko': '이 조건에 맞는 투어가 없습니다.', 'zh': '没有符合这个条件的行程。',
}

RESET = {
 'en': 'Show all', 'de': 'Alle zeigen', 'fr': 'Tout afficher', 'es': 'Ver todos', 'it': 'Mostra tutti',
 'pt': 'Ver todas', 'nl': 'Alles tonen', 'ar': 'اعرض الكل', 'ru': 'Показать все', 'pl': 'Pokaż wszystkie',
 'sv': 'Visa alla', 'da': 'Vis alle', 'cs': 'Zobrazit vše', 'tr': 'Tümünü göster', 'ja': 'すべて表示',
 'ko': '전체 보기', 'zh': '显示全部',
}

EN_ONLY = {
 'en': 'This page is in English only.', 'de': 'Diese Seite gibt es nur auf Englisch.',
 'fr': "Cette page est uniquement en anglais.", 'es': 'Esta página solo está en inglés.',
 'it': 'Questa pagina è solo in inglese.', 'pt': 'Esta página está apenas em inglês.',
 'nl': 'Deze pagina is alleen in het Engels.', 'ar': 'هذه الصفحة بالإنجليزية فقط.',
 'ru': 'Эта страница только на английском.', 'pl': 'Ta strona jest tylko po angielsku.',
 'sv': 'Den här sidan finns bara på engelska.', 'da': 'Denne side findes kun på engelsk.',
 'cs': 'Tato stránka je jen v angličtině.', 'tr': 'Bu sayfa yalnızca İngilizce.',
 'ja': 'このページは英語のみです。', 'ko': '이 페이지는 영어로만 제공됩니다.', 'zh': '本页面仅有英文。',
}

COUNT_ONE = {
 'en': '{n} trip', 'de': '{n} Reise', 'fr': '{n} voyage', 'es': '{n} viaje', 'it': '{n} viaggio',
 'pt': '{n} viagem', 'nl': '{n} reis', 'ar': 'رحلة واحدة', 'ru': '{n} поездка', 'pl': '{n} wyjazd',
 'sv': '{n} resa', 'da': '{n} tur', 'cs': '{n} zájezd', 'tr': '{n} tur', 'ja': '{n}件のツアー',
 'ko': '투어 {n}개', 'zh': '{n} 条行程',
}

SPRINGS = {
 'en': 'Hot springs', 'de': 'Quellen', 'fr': 'Sources', 'es': 'Manantiales', 'it': 'Sorgenti',
 'pt': 'Fontes', 'nl': 'Bronnen', 'ar': 'العيون', 'ru': 'Источники', 'pl': 'Źródła', 'sv': 'Källor',
 'da': 'Kilder', 'cs': 'Prameny', 'tr': 'Kaynaklar', 'ja': '泉', 'ko': '샘', 'zh': '泉水',
}

# "2 days" / "3 days" badge on the trip photos, per language
DAYS = {
 'en': {2: '2 days', 3: '3 days'}, 'de': {2: '2 Tage', 3: '3 Tage'}, 'fr': {2: '2 jours', 3: '3 jours'},
 'es': {2: '2 días', 3: '3 días'}, 'it': {2: '2 giorni', 3: '3 giorni'}, 'pt': {2: '2 dias', 3: '3 dias'},
 'nl': {2: '2 dagen', 3: '3 dagen'}, 'ar': {2: 'يومان', 3: '3 أيام'}, 'ru': {2: '2 дня', 3: '3 дня'},
 'pl': {2: '2 dni', 3: '3 dni'}, 'sv': {2: '2 dagar', 3: '3 dagar'}, 'da': {2: '2 dage', 3: '3 dage'},
 'cs': {2: '2 dny', 3: '3 dny'}, 'tr': {2: '2 gün', 3: '3 gün'}, 'ja': {2: '2日間', 3: '3日間'},
 'ko': {2: '2일', 3: '3일'}, 'zh': {2: '2 天', 3: '3 天'},
}

# review proof beside the H1 on every tour page
REVIEW = {
 'en': '5.0 · 15 reviews on TripAdvisor', 'de': '5,0 · 15 Bewertungen auf TripAdvisor',
 'fr': '5,0 · 15 avis sur TripAdvisor', 'es': '5,0 · 15 opiniones en TripAdvisor',
 'it': '5,0 · 15 recensioni su TripAdvisor', 'pt': '5,0 · 15 avaliações no TripAdvisor',
 'nl': '5,0 · 15 beoordelingen op TripAdvisor', 'ar': '5.0 · 15 تقييمًا على TripAdvisor',
 'ru': '5,0 · 15 отзывов на TripAdvisor', 'pl': '5,0 · 15 opinii na TripAdvisor',
 'sv': '5,0 · 15 omdömen på TripAdvisor', 'da': '5,0 · 15 anmeldelser på TripAdvisor',
 'cs': '5,0 · 15 recenzí na TripAdvisor', 'tr': "5,0 · TripAdvisor'da 15 yorum",
 'ja': '5.0 · TripAdvisorの15件のレビュー', 'ko': '5.0 · TripAdvisor 리뷰 15개',
 'zh': '5.0 · TripAdvisor 15 条评价',
}

ALL_PHOTOS = {
 'en': 'All photos', 'de': 'Alle Fotos', 'fr': 'Toutes les photos', 'es': 'Todas las fotos',
 'it': 'Tutte le foto', 'pt': 'Todas as fotos', 'nl': 'Alle foto\u2019s', 'ar': 'كل الصور',
 'ru': 'Все фото', 'pl': 'Wszystkie zdjęcia', 'sv': 'Alla foton', 'da': 'Alle fotos',
 'cs': 'Všechny fotky', 'tr': 'Tüm fotoğraflar', 'ja': 'すべての写真', 'ko': '모든 사진', 'zh': '全部照片',
}

# "from $265 per person", the same shape the site already uses in English.
# The dollar figure is written exactly as the site writes it.
PRICE = {
 'en': 'From $%d per person', 'de': 'Ab %d USD pro Person', 'fr': 'À partir de %d USD par personne',
 'es': 'Desde %d USD por persona', 'it': 'Da %d USD a persona', 'pt': 'A partir de %d USD por pessoa',
 'nl': 'Vanaf %d USD per persoon', 'ar': 'من %d دولارًا للشخص', 'ru': 'От %d USD с человека',
 'pl': 'Od %d USD za osobę', 'sv': 'Från %d USD per person', 'da': 'Fra %d USD pr. person',
 'cs': 'Od %d USD na osobu', 'tr': "Kişi başı %d USD'den", 'ja': '1名あたり%dドルから',
 'ko': '1인당 %d달러부터', 'zh': '每人 %d 美元起',
}

# program key -> price per person. Kareem confirmed this mapping on 14 Dec:
# Gara 3 days 265, Bahariya 3 days 245, Explorer 3 days 235. The 2-day core trip
# already shows 125 on its own page. /white-desert-camping-bahariya/ stays without a price.
PROGRAM_PRICE = {'safari-2': 125, 'gara-3': 265, 'bahariya-3': 245, 'explorer-3': 235}
