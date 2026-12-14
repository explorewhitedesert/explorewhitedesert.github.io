#!/usr/bin/env python3
"""Booking policy: shared departures run every Thursday on the 2-day trip.

Owner's answer (Dec 14, via main): shared departures run every Thursday. /book/ is
correct as it stands; the booking policy is the page that was wrong. This script
replaces the old "no fixed departure dates, you choose the date" wording with the
Thursday rule, in English and in every language section.

Private trips stay on request, which is a different thing.

Run from the repo root: python3 scripts/_fix_departures.py
Every replacement must match exactly once, or the script stops.
"""
import io, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# page path -> list of (old, new) exact HTML substrings
FIXES = {
    'booking-policy': [
        ("Shared departures run on the 2-day trip every Thursday through the season. If another date suits you better, send it to us and we will tell you what is possible.",
         "Shared departures run on the 2-day trip every Thursday through the season. A private trip on another date is on request: send us the dates and we will tell you what is possible."),
    ],
    'ar/booking-policy': [
        ("لا توجد مواعيد خروج ثابتة: أنت تختار التاريخ.",
         "الرحلة الخاصة تنطلق في التاريخ الذي تختاره. الرحلات المشتركة تنطلق مع رحلة اليومين كل خميس، طوال الموسم."),
    ],
    'cs/booking-policy': [
        ("Nejsou žádné pevné termíny odjezdu: datum si vybíráte vy.",
         "Soukromý zájezd odjíždí v datum, které si vyberete. Společné odjezdy jsou s dvoudenním zájezdem každý čtvrtek, po celou sezónu."),
    ],
    'da/booking-policy': [
        ("Der er ingen faste afgangsdatoer: du vælger datoen.",
         "En privat tur afgår på den dato, du vælger. Fælles afgange er med 2-dages turen hver torsdag, hele sæsonen."),
    ],
    'de/booking-policy': [
        ("Es gibt keine festen Abfahrtstermine: Sie wählen das Datum.",
         "Eine private Reise startet an dem Datum, das Sie wählen. Geteilte Abfahrten fahren mit der 2-Tage-Tour jeden Donnerstag, die ganze Saison."),
    ],
    'es/booking-policy': [
        ("No hay fechas de salida fijas: tú eliges la fecha.",
         "Un viaje privado sale en la fecha que elijas. Las salidas compartidas son con el viaje de 2 días todos los jueves, durante toda la temporada."),
    ],
    'fr/booking-policy': [
        ("Il n'y a pas de dates de départ fixes : vous choisissez la date.",
         "Un voyage privé part à la date que vous choisissez. Les départs partagés ont lieu avec le circuit de 2 jours tous les jeudis, pendant toute la saison."),
    ],
    'it/booking-policy': [
        ("Non ci sono date di partenza fisse: scegli tu la data.",
         "Un viaggio privato parte nella data che scegli. Le partenze condivise sono con il viaggio di 2 giorni ogni giovedì, per tutta la stagione."),
    ],
    'ja/booking-policy': [
        ("出発日は固定ではなく、お客様が日付を選べます。",
         "プライベートツアーはお客様が選んだ日付で出発します。混載（シェア）の出発は2日間ツアーで毎週木曜日です（シーズン中）。"),
    ],
    'ko/booking-policy': [
        ("출발 날짜는 고정되어 있지 않고 고객님이 날짜를 정합니다.",
         "프라이빗 투어는 고객님이 정한 날짜에 출발합니다. 함께 가는 공동 출발은 2일 투어로 매주 목요일에 있습니다(시즌 중)."),
    ],
    'nl/booking-policy': [
        ("Er zijn geen vaste vertrekdata: jij kiest de datum.",
         "Een privéreis vertrekt op de datum die jij kiest. Gedeelde vertrekken zijn met de 2-daagse trip elke donderdag, het hele seizoen."),
    ],
    'pl/booking-policy': [
        ("Nie ma stałych terminów wyjazdów: datę wybierasz Ty.",
         "Wyjazd prywatny startuje w wybranym przez Ciebie terminie. Wyjazdy wspólne odbywają się z wyjazdem 2-dniowym w każdy czwartek, przez cały sezon."),
    ],
    'pt/booking-policy': [
        ("Não há datas de partida fixas: escolhes a data.",
         "Uma viagem privada parte na data que escolheres. As partidas partilhadas são com a viagem de 2 dias todas as quintas-feiras, durante toda a temporada."),
    ],
    'ru/booking-policy': [
        ("Фиксированных дат выезда нет: дату выбираете вы.",
         "Частная поездка отправляется в выбранную вами дату. Совместные выезды идут с двухдневным туром каждый четверг, весь сезон."),
    ],
    'sv/booking-policy': [
        ("Det finns inga fasta avgångsdatum: du väljer datum.",
         "En privat resa avgår på det datum du väljer. Gemensamma avgångar är med 2-dagarsresan varje torsdag, hela säsongen."),
    ],
    'tr/rezervasyon-ve-odeme': [
        ("Paylaşımlı kalkışlarda sabit bir takvim yok: tarih WhatsApp'ta kararlaştırılır, size uyan günleri yazın, mümkün olanı söyleyelim.",
         "Özel tur, sizin seçtiğiniz tarihlerde yapılır. Paylaşımlı kalkışlar 2 günlük turda her perşembe yapılır, sezon boyunca."),
    ],
    'zh/yuding-yu-zhifu': [
        ("没有固定出发日，日期由您选。",
         "私人行程按您选的日期出发。拼团出发是两天一晚的行程，每周四发团，整个季节都有。"),
        ("私人行程按您选的日期出发；拼团的日期在 WhatsApp 上商定，把您方便的几天发给我们，我们告诉您哪几天可以。",
         "私人行程按您选的日期出发；拼团行程每周四出发，整个季节都有。如果您的日期不合适，告诉我们，我们看能不能安排私人行程。"),
    ],
}


def main():
    total = 0
    problems = []
    for page, pairs in FIXES.items():
        path = os.path.join(ROOT, page, 'index.html')
        with io.open(path, encoding='utf-8') as fh:
            src = fh.read()
        out = src
        for old, new in pairs:
            n = out.count(old)
            if n != 1:
                problems.append('%s: expected 1 match, found %d for %r' % (page, n, old[:60]))
                continue
            out = out.replace(old, new)
            total += 1
        if out != src:
            with io.open(path, 'w', encoding='utf-8') as fh:
                fh.write(out)
    print('replacements applied:', total)
    if problems:
        print('PROBLEMS:')
        for p in problems:
            print(' -', p)
        sys.exit(1)


if __name__ == '__main__':
    main()
