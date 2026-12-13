#!/usr/bin/env python3
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _shared import TH, TD, TDB, TBL, hero
from _mk_ko1 import our_pick_ko, ASK, WAINLINE, WA, cards

URL = 'https://explorewhitedesert.com/ko/guides/hayan-sagmak-okineun-payum/'
EN = 'https://explorewhitedesert.com/guides/white-desert-or-fayoum/'

body = []
body.append('<div class="wrap">')
body.append('<div class="crumbs"><a href="/ko/">홈</a> &rsaquo; <a href="/ko/guides/">가이드</a> &rsaquo; 하얀 사막 또는 파이윰</div>')
body.append(hero('/img/mushroom-chicken-golden-wide.webp', '황금빛 저녁의 하얀 사막 백악 지형', 1080, 810))
body.append('<h1>하얀 사막 또는 파이윰: 이틀 대 하루</h1>')
body.append('<p class="meta">Explore White Desert &middot; 2026년 12월</p>')
body.append('<p class="lede">파이윰은 카이로에서 하루로 다녀올 수 있는 사막입니다. 하얀 사막은 하룻밤이 필요합니다. 선택이 결국 시간에 관한 것이라면, 이 글이 정직한 비교입니다. 각 여행이 주는 것, 이동에 드는 시간, 그리고 다른 쪽이 더 나은 경우까지.</p>')
body.append(ASK)
body.append(WAINLINE)

body.append('<h2>한 줄 요약</h2>')
body.append(TBL + '<thead><tr><th style="%s"></th><th style="%s">파이윰</th><th style="%s">하얀 사막</th></tr></thead><tbody>' % (TH, TH, TH)
    + '<tr><td style="%s">카이로에서 거리</td><td style="%s">파이윰 시내 약 100km, 와디엘라얀 130~170km</td><td style="%s">약 570km, 바하리야까지 370km</td></tr>' % (TDB, TD, TD)
    + '<tr><td style="%s">편도 이동 시간</td><td style="%s">2~3시간</td><td style="%s">4~5시간</td></tr>' % (TDB, TD, TD)
    + '<tr><td style="%s">필요한 기간</td><td style="%s">긴 하루</td><td style="%s">1박 2일</td></tr>' % (TDB, TD, TD)
    + '<tr><td style="%s">무엇인가</td><td style="%s">호수와 폭포, 도예 마을, 화석 지대가 있는 오아시스</td><td style="%s">사방이 빈 백악 지형의 국립공원</td></tr>' % (TDB, TD, TD)
    + '<tr><td style="%s">숙소</td><td style="%s">그날 밤 카이로</td><td style="%s">백악 사이 캠프의 텐트</td></tr>' % (TDB, TD, TD)
    + '<tr><td style="%s">어울리는 여행</td><td style="%s">하루가 비는 일정, 캠핑을 원하지 않는 일행</td><td style="%s">도시 밖에서의 하룻밤과 다른 곳에 없는 풍경</td></tr>' % (TDB, TD, TD)
    + '</tbody></table>')

body.append('<h2>파이윰이 주는 것</h2>')
body.append('<p>파이윰은 카이로에서 남서쪽으로 약 100km 떨어진 분지로, 도시에서 가장 가까운 진짜 사막입니다. 카룬 호수와 물새, 와디엘라얀의 폭포, 모래언덕과 매직 레이크, 튀니스 마을의 도예 공방, 그리고 사천만 년 전 이곳 바다를 헤엄치던 고래의 골격이 그대로 드러난 와디엘히탄(고래 계곡)이 있습니다. 2005년 유네스코 세계유산이 되었습니다.</p>')
body.append('<p>문제는 규모입니다. 명소가 보호구역 전체에 흩어져 있고, 와디엘히탄으로 가는 마지막 구간은 4x4가 필요한 비포장길입니다. 모두 보려는 당일치는 절반을 차에서 보냅니다. 여섯 곳을 급하게 도는 것보다 두세 곳을 제대로 보는 편이 낫습니다.</p>')

body.append('<h2>하얀 사막이 주는 것</h2>')
body.append('<p>하얀 사막은 완전히 다른 곳입니다. 바람이 깎은 백악의 버섯과 아치, 마을이 없는 공원, 그리고 파이윰에 없는 밤. 백악 위의 일몰, 캠프의 저녁, 도시 불빛 없는 하늘, 지형 위로 오르는 일출, 그리고 다음 날 저녁 카이로로 돌아오는 길입니다.</p>')
body.append('<p>고속도로로 370km를 달려 바하리야에 도착한 뒤 4x4로 들어가며, 총 570km입니다. 그 거리 때문에 이틀이 필요하고, 그 거리 때문에 이렇게 비어 있습니다.</p>')
body.append(WAINLINE)

body.append('<h2>파이윰이 더 나은 경우</h2>')
body.append('<ul>'
    '<li><b>하루만 있을 때.</b> 파이윰은 당일치기가 되고, 하얀 사막은 솔직히 안 됩니다.</li>'
    '<li><b>물과 초록을 원할 때.</b> 폭포, 호수, 야자수, 마을에서의 점심이 하루에 들어 있습니다.</li>'
    '<li><b>캠핑을 안 하는 일행과 함께일 때.</b> 그날 밤 카이로에서 잡니다.</li>'
    '<li><b>화석을 보고 싶을 때.</b> 와디엘히탄은 이집트에서 유일하고, 하얀 사막에는 그런 것이 없습니다.</li>'
    '<li><b>이동과 시간, 준비를 줄이고 싶을 때.</b></li>'
    '</ul>')

body.append('<h2>하얀 사막이 더 나은 경우</h2>')
body.append('<ul>'
    '<li><b>하룻밤을 낼 수 있을 때.</b> 하얀 사막은 밤의 경험이고, 당일치는 대부분을 놓칩니다.</li>'
    '<li><b>풍경을 원할 때.</b> 백악 지형, 검은 사막, 크리스털 마운틴, 아가바트 계곡이 들어오는 길에 있습니다.</li>'
    '<li><b>별을 원할 때.</b> 파이윰은 인구 이천만 도시에서 한 시간 거리이고, 하얀 사막은 아닙니다.</li>'
    '<li><b>사막이 사막처럼 느껴지길 원할 때.</b> 비어 있고 조용하며 밤에는 춥습니다.</li>'
    '</ul>')

body.append('<h2>둘 다 할 수 있나요?</h2>')
body.append('<p>네, 사흘이면 좋은 조합입니다. 하루는 파이윰 당일치기, 다음 이틀은 하얀 사막 1박 2일. 같은 도시에서 서로 다른 방향으로 출발하므로 낭비되는 이동이 없습니다. 다만 하얀 사막에서 돌아오는 날은 17~18시에 카이로에 도착하니, 그 뒤에 박물관이나 항공편을 잡지 마세요.</p>')

body.append('<h2>자주 묻는 질문</h2>')
body.append('<h3 style="font-size:1.1rem;margin:22px 0 4px">당일치기라면 파이윰과 하얀 사막 중 어디가 좋나요?</h3>')
body.append('<p>파이윰입니다. 편도 2~3시간으로 4~5시간보다 짧고, 명소가 하루에 묶을 수 있을 만큼 가깝습니다. 하얀 사막 당일치기도 있지만, 공원에서 몇 시간을 보내기 위해 차에서 열 시간을 보내는 일입니다.</p>')
body.append('<h3 style="font-size:1.1rem;margin:22px 0 4px">파이윰도 사막인가요?</h3>')
body.append('<p>일부만 그렇습니다. 호수와 마을이 있는 농경 분지이고 사방이 사막으로 둘러싸여 있으며, 와디엘라얀과 와디엘히탄 주변 보호구역은 진짜 사막입니다. 텅 빈 사막의 느낌을 원한다면 하얀 사막입니다.</p>')
body.append('<h3 style="font-size:1.1rem;margin:22px 0 4px">파이윰은 카이로에서 얼마나 먼가요?</h3>')
body.append('<p>파이윰 시내까지 약 100km로 한 시간 반에서 두 시간입니다. 와디엘라얀은 경로에 따라 130~170km, 와디엘히탄은 약 190km로 마지막 비포장 구간을 포함해 세 시간 정도입니다.</p>')
body.append('</div>')

body.append(our_pick_ko('하루만 있거나 일행 중 캠핑을 원하지 않는 사람이 있다면 파이윰이 더 나은 선택입니다.'))

body.append('<div class="wrap"><div class="cta"><h2>하룻밤이 차이를 만듭니다</h2>\n'
    '<p style="color:#d8cfc4">카이로 출발 하얀 사막 1박 2일, 주소지 픽업, 다음 날 저녁 귀환. 모든 내용은 왓츠앱으로 서면 확인됩니다.</p>\n'
    '<a data-placement="in-text" class="btn" href="' + WA + '" rel="noopener">왓츠앱으로 문의</a>'
    '<a class="btn btn2" href="/ko/hayan-sagmak-safari-2il/">전체 일정 보기</a></div></div>')

body.append('<div class="wrap"><h2>다른 가이드</h2>')
body.append(cards([
    ('/ko/guides/hayan-sagmak-okineun-siwa/', '/img/chalk-sunset-wide-1200.webp', '해질녘 하얀 사막의 백악 지형', 1200, 920,
     '하얀 사막 또는 시와?', '이틀 대 나흘, 그리고 시와가 나은 경우.'),
    ('/ko/guides/hayan-sagmak-dangil-vs-1bag/', '/img/tent-sunset.webp', '해질녘 하얀 사막의 텐트', 846, 1128,
     '당일치기 아니면 1박?', '당일치기가 놓치는 것과 하룻밤이 핵심인 이유.'),
    ('/ko/guides/hayan-sagmak-choejeok-sigi/', '/img/camp-sunrise.webp', '하얀 사막의 일출과 텐트', 1080, 1350,
     '가장 좋은 시기', '계절에 따라 여행이 어떻게 달라지는지, 달마다.'),
]))
body.append('</div>')

body.append('<div class="wrap">')
body.append('<aside class="cite-us" style="margin-top:36px;background:#fffdf9;border:1px solid #e5dccf;border-radius:14px;padding:18px 20px">\n'
    '<h2 style="font-size:1.05rem;margin:0 0 8px">이 가이드 인용하기</h2>\n'
    '<p style="font-size:.9rem;color:#5a5044;margin:0 0 10px">하얀 사막에 대해 쓰시나요? 원문 링크와 함께 이 가이드를 인용하셔도 됩니다:</p>\n'
    '<textarea readonly onclick="this.select()" style="width:100%;font:12px/1.5 monospace;padding:10px;border:1px solid #e5dccf;border-radius:8px;background:#f7f1e7" rows="2">'
    '&lt;a href=&quot;' + URL + '&quot;&gt;하얀 사막 또는 파이윰: 이틀 대 하루 - Explore White Desert&lt;/a&gt;</textarea>\n</aside>')
body.append('<div class="ewd-plan" style="max-width:760px;margin:26px auto;padding:16px 20px;background:#fff;'
    'border:1px solid rgba(43,28,16,.12);border-radius:14px"><b>여행 계획:</b> '
    '<a href="/ko/hayan-sagmak-safari-2il/">카이로 출발 하얀 사막 1박 2일</a> &middot; '
    '<a href="/ko/guides/hayan-sagmak-okineun-siwa/">하얀 사막 또는 시와</a> &middot; '
    '<a href="/ko/faq/">FAQ</a></div>')
body.append('<div class="ewd-wacta" style="max-width:760px;margin:26px auto;padding:18px 20px;background:#fff;'
    'border:1px solid rgba(43,28,16,.12);border-radius:14px;text-align:center">'
    '<p style="margin:0 0 10px;font-weight:700">하얀 사막으로 떠날 준비가 되셨나요? 왓츠앱으로 문의하세요.</p>'
    '<a data-placement="in-text" href="' + WA + '" rel="noopener" style="display:inline-block;background:#1faa55;'
    'color:#fff;text-decoration:none;padding:12px 26px;border-radius:999px;font-weight:700">왓츠앱으로 예약</a></div>')
body.append('</div>')

cfg = {
    'url': URL,
    'title': '하얀 사막 또는 파이윰? 이틀 대 하루',
    'desc': '파이윰은 카이로에서 하루, 하얀 사막은 하룻밤이 필요합니다. 각 여행이 주는 것, 이동 시간, 그리고 파이윰이 더 나은 경우를 정직하게 비교합니다.',
    'og_image': 'https://explorewhitedesert.com/img/mushroom-chicken-golden-wide.webp',
    'ld_headline': '하얀 사막 또는 파이윰: 이틀 대 하루',
    'ld_desc': '카이로 출발 사막 여행 두 가지를 비교합니다. 파이윰은 하루, 하얀 사막은 이틀. 각 여행이 주는 것과 이동 시간.',
    'hreflang': [('ko', URL), ('en', EN), ('en-US', EN), ('en-GB', EN), ('en-AU', EN), ('x-default', EN)],
    'faq': [
        ('당일치기라면 파이윰과 하얀 사막 중 어디가 좋나요?', '파이윰입니다. 편도 2~3시간으로 4~5시간보다 짧고, 명소가 하루에 묶을 수 있을 만큼 가깝습니다. 하얀 사막 당일치기도 있지만, 공원에서 몇 시간을 보내기 위해 차에서 열 시간을 보내는 일입니다.'),
        ('파이윰도 사막인가요?', '일부만 그렇습니다. 호수와 마을이 있는 농경 분지이고 사방이 사막으로 둘러싸여 있으며, 와디엘라얀과 와디엘히탄 주변 보호구역은 진짜 사막입니다. 텅 빈 사막의 느낌을 원한다면 하얀 사막입니다.'),
        ('파이윰은 카이로에서 얼마나 먼가요?', '파이윰 시내까지 약 100km로 한 시간 반에서 두 시간입니다. 와디엘라얀은 경로에 따라 130~170km, 와디엘히탄은 약 190km로 마지막 비포장 구간을 포함해 세 시간 정도입니다.'),
        ('파이윰과 하얀 사막을 함께 갈 수 있나요?', '사흘 일정으로 가능합니다. 하루는 파이윰, 다음 이틀은 하얀 사막 1박 2일. 같은 도시에서 다른 방향으로 출발하므로 낭비되는 이동이 없습니다.'),
    ],
    'body': '\n'.join(body),
    'cite': '',
}
json.dump(cfg, open('/tmp/ko2.json', 'w', encoding='utf-8'), ensure_ascii=False)
print('ok', len(cfg['body']))
