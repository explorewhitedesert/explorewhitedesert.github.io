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
 'en': 'Springs', 'de': 'Quellen', 'fr': 'Sources', 'es': 'Manantiales', 'it': 'Sorgenti',
 'pt': 'Fontes', 'nl': 'Bronnen', 'ar': 'العيون', 'ru': 'Источники', 'pl': 'Źródła', 'sv': 'Källor',
 'da': 'Kilder', 'cs': 'Prameny', 'tr': 'Kaynaklar', 'ja': '泉', 'ko': '샘', 'zh': '泉水',
}
