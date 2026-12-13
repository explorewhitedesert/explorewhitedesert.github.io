#!/usr/bin/env python3
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _shared import TH, TD, TDB, TBL, hero
from _mk_ko1 import our_pick_ko, ASK, WAINLINE, WA, cards

URL = 'https://explorewhitedesert.com/ko/guides/kairo-hayan-sagmak-tueo-bigyo/'
EN = 'https://explorewhitedesert.com/guides/best-desert-trips-from-cairo/'

body = []
body.append('<div class="wrap">')
body.append('<div class="crumbs"><a href="/ko/">홈</a> &rsaquo; <a href="/ko/guides/">가이드</a> &rsaquo; 카이로 출발 사막 투어</div>')
body.append(hero('/img/chalk-vista.webp', '능선에서 본 하얀 사막의 백악 지대', 1024, 1280))
body.append('<h1>카이로 출발 사막 투어, 정직하게 비교합니다</h1>')
body.append('<p class="meta">Explore White Desert &middot; 2026년 12월</p>')
body.append('<p class="lede">카이로는 서부 사막의 가장자리에 있고, 도시에서 갈 수 있는 사막 여행은 서로 다른 네다섯 가지입니다. 서로 바꿔 쓸 수 있는 것이 아닙니다. 반나절이면 되는 것도 있고 나흘이 필요한 것도 있습니다. 각 여행이 무엇인지, 얼마나 걸리는지, 누구에게 맞는지 정리했습니다.</p>')
body.append(ASK)
body.append(WAINLINE)

body.append('<h2>다섯 가지를 나란히</h2>')
body.append(TBL + '<thead><tr><th style="%s">여행</th><th style="%s">카이로에서</th><th style="%s">기간</th><th style="%s">누구에게</th></tr></thead><tbody>' % (TH, TH, TH, TH)
    + '<tr><td style="%s">와디데글라</td><td style="%s">도시 외곽, 마아디 인근</td><td style="%s">반나절</td><td style="%s">도시를 벗어나지 않고 협곡을 걷고 싶을 때</td></tr>' % (TDB, TD, TD, TD)
    + '<tr><td style="%s">파이윰</td><td style="%s">약 100km, 와디엘히탄은 190km</td><td style="%s">하루</td><td style="%s">폭포, 호수, 도예 마을, 고래 화석</td></tr>' % (TDB, TD, TD, TD)
    + '<tr><td style="%s">하얀 사막</td><td style="%s">약 570km, 바하리야까지 370km</td><td style="%s">1박 2일</td><td style="%s">백악 지형, 캠핑, 별이 쏟아지는 밤</td></tr>' % (TDB, TD, TD, TD)
    + '<tr><td style="%s">바하리야 당일치기</td><td style="%s">약 370km</td><td style="%s">긴 하루</td><td style="%s">이틀이 어려울 때 검은 사막을 맛보고 싶을 때</td></tr>' % (TDB, TD, TD, TD)
    + '<tr><td style="%s">시와</td><td style="%s">약 750km</td><td style="%s">나흘</td><td style="%s">샘, 소금 호수, 오아시스 마을과 신전</td></tr>' % (TDB, TD, TD, TD)
    + '</tbody></table>')

body.append('<h2>와디데글라: 도시 외곽의 사막</h2>')
body.append('<p>마아디 인근 도시 남쪽 끝의 석회암 협곡으로 1999년부터 보호구역입니다. 절벽과 바위에 남은 해양 화석, 걷기와 자전거를 위한 길이 있는 약 30km의 계곡입니다. 마아디의 호텔에서 한 시간이면 안에 있고 점심 전에 나올 수 있습니다.</p>')
body.append('<p>도시 외곽의 협곡이지, 사람들이 이집트까지 와서 보는 사막은 아닙니다. 시간이 남는 오전이 있다면 좋은 선택이고, 하얀 사막을 대신하지는 못합니다.</p>')

body.append('<h2>파이윰: 하루로 끝나는 사막</h2>')
body.append('<p>카이로에서 남서쪽 약 100km, 하루 안에 사막을 제대로 느낄 수 있는 가장 가까운 곳입니다. 카룬 호수, 와디엘라얀의 폭포, 모래언덕과 매직 레이크, 튀니스의 도예 공방, 그리고 사천만 년 된 고래 골격이 드러난 와디엘히탄. 2005년 유네스코 세계유산입니다.</p>')
body.append('<p>솔직한 단점: 명소가 보호구역에 흩어져 있고, 와디엘히탄까지 마지막 구간은 비포장입니다. 모두 보려는 당일치는 절반을 차에서 보냅니다. 마을과 호수가 있는 오아시스이므로 하얀 사막처럼 텅 비어 있지도 않습니다.</p>')
body.append(WAINLINE)

body.append('<h2>하얀 사막: 이틀, 그리고 저희가 운영하는 여행</h2>')
body.append('<p>고속도로로 바하리야까지 약 370km, 그다음 4x4로 백악 지형의 국립공원에 들어갑니다. 총 570km입니다. 여행은 이틀입니다. 검은 사막, 차가운 샘, 크리스털 마운틴, 아가바트 계곡을 지나 백악 사이 캠프에서 하룻밤, 그리고 일출과 지형을 보고 카이로로 돌아옵니다.</p>')
body.append('<p>이 목록의 다른 무엇보다 나은 점: 풍경, 비어 있음, 그리고 밤. 치르는 것: 이틀과 긴 이동, 그리고 호텔이 아니라 텐트에서의 잠. 둘 중 하나가 문제라면 파이윰이 정직한 대안입니다.</p>')

body.append('<h2>바하리야 당일치기</h2>')
body.append('<p>가능은 합니다만 솔직히 말하면, 편도 370km는 오아시스와 검은 사막에서 몇 시간을 보내기 위해 7~8시간을 운전하는 일입니다. 이미 바하리야에 묵거나 정말 하루밖에 없다면 말이 됩니다. 다만 하얀 사막의 가장 좋은 순간은 당일치기 손님이 떠난 뒤에 시작되므로, 그 매력을 다 보지는 못합니다.</p>')

body.append('<h2>시와: 나흘짜리</h2>')
body.append('<p>도로로 약 750km, 북서쪽으로 엘알라메인까지, 해안도로를 따라 마르사마트루흐까지, 다시 남쪽으로 300km. 편도 9시간, 휴식 포함 10시간입니다. 시와는 샘과 소금 호수, 무너진 샬리 요새, 알렉산더 대왕이 신탁을 들은 신전이 있는 오아시스 마을입니다.</p>')
body.append('<p>이 중 가장 풍부한 여행이고 시간을 가장 많이 쓰는 여행입니다. 나흘이 최소한의 합리적인 길이이며 그중 이틀은 거의 이동입니다.</p>')

body.append('<h2>1분 안에 고르기</h2>')
body.append('<ul>'
    '<li><b>반나절, 계획 없이:</b> 와디데글라.</li>'
    '<li><b>하루, 일행에 캠핑을 안 하는 사람이 있음:</b> 파이윰.</li>'
    '<li><b>이틀, 풍경과 별을 원함:</b> 하얀 사막.</li>'
    '<li><b>나흘 이상, 도시와 물과 역사를 원함:</b> 시와.</li>'
    '</ul>')
body.append('<p>저희는 이 목록에서 하얀 사막 여행만 운영합니다. 나머지는 판매 페이지가 아니라 비교로 읽어 주세요. 다른 선택이 일정에 더 맞는다면 그것을 고르세요.</p>')

body.append('<h2>자주 묻는 질문</h2>')
body.append('<h3 style="font-size:1.1rem;margin:22px 0 4px">카이로에서 가장 좋은 사막 투어는 무엇인가요?</h3>')
body.append('<p>이틀이면 하얀 사막입니다. 사람들이 이집트까지 와서 보는 풍경이고, 밤이 핵심입니다. 하루면 파이윰, 나흘 이상이면 시와입니다.</p>')
body.append('<h3 style="font-size:1.1rem;margin:22px 0 4px">카이로에서 하루로 사막을 볼 수 있나요?</h3>')
body.append('<p>네, 두 시간 거리의 파이윰이나 도시 외곽 와디데글라에서 반나절이면 가능합니다. 하얀 사막은 당일치기가 아닙니다. 570km이고 가장 좋은 순간은 밤에 옵니다.</p>')
body.append('<h3 style="font-size:1.1rem;margin:22px 0 4px">카이로에서 가장 가까운 사막은 어디인가요?</h3>')
body.append('<p>도시 남쪽 끝의 와디데글라입니다. 그다음이 약 100km의 파이윰, 370km의 바하리야 오아시스, 750km의 시와 순서입니다.</p>')
body.append('</div>')

body.append(our_pick_ko('다른 선택이 일정에 더 맞는다면 그것을 고르세요. 이 비교는 쓰라고 있는 것입니다.'))

body.append('<div class="wrap"><div class="cta"><h2>이틀짜리 여행</h2>\n'
    '<p style="color:#d8cfc4">카이로 출발 하얀 사막, 주소지 픽업, 백악 사이에서의 하룻밤, 다음 날 저녁 귀환. 모든 내용은 왓츠앱으로 서면 확인됩니다.</p>\n'
    '<a data-placement="in-text" class="btn" href="' + WA + '" rel="noopener">왓츠앱으로 문의</a>'
    '<a class="btn btn2" href="/ko/hayan-sagmak-safari-2il/">전체 일정 보기</a></div></div>')

body.append('<div class="wrap"><h2>다른 가이드</h2>')
body.append(cards([
    ('/ko/guides/hayan-sagmak-okineun-siwa/', '/img/chalk-sunset-wide-1200.webp', '해질녘 하얀 사막의 백악 지형', 1200, 920,
     '하얀 사막 또는 시와?', '이틀 대 나흘, 그리고 시와가 나은 경우.'),
    ('/ko/guides/hayan-sagmak-okineun-payum/', '/img/mushroom-chicken-golden-wide.webp', '황금빛 저녁의 하얀 사막 백악 지형', 1080, 810,
     '하얀 사막 또는 파이윰?', '파이윰은 하루, 하얀 사막은 하룻밤이 필요합니다.'),
    ('/ko/guides/hayan-sagmak-tueo-eopche-seontaek/', '/img/guests-landcruiser.webp', '하얀 사막에서 4x4와 캠핑 장비를 앞에 둔 게스트들', 928, 1238,
     '투어 업체 선택', '현지 팀과 중개업자를 가르는 다섯 가지 질문.'),
]))
body.append('</div>')

body.append('<div class="wrap">')
body.append('<aside class="cite-us" style="margin-top:36px;background:#fffdf9;border:1px solid #e5dccf;border-radius:14px;padding:18px 20px">\n'
    '<h2 style="font-size:1.05rem;margin:0 0 8px">이 가이드 인용하기</h2>\n'
    '<p style="font-size:.9rem;color:#5a5044;margin:0 0 10px">하얀 사막에 대해 쓰시나요? 원문 링크와 함께 이 가이드를 인용하셔도 됩니다:</p>\n'
    '<textarea readonly onclick="this.select()" style="width:100%;font:12px/1.5 monospace;padding:10px;border:1px solid #e5dccf;border-radius:8px;background:#f7f1e7" rows="2">'
    '&lt;a href=&quot;' + URL + '&quot;&gt;카이로 출발 사막 투어, 정직하게 비교합니다 - Explore White Desert&lt;/a&gt;</textarea>\n</aside>')
body.append('<div class="ewd-plan" style="max-width:760px;margin:26px auto;padding:16px 20px;background:#fff;'
    'border:1px solid rgba(43,28,16,.12);border-radius:14px"><b>여행 계획:</b> '
    '<a href="/ko/hayan-sagmak-safari-2il/">카이로 출발 하얀 사막 1박 2일</a> &middot; '
    '<a href="/ko/guides/hayan-sagmak-choejeok-sigi/">가장 좋은 시기</a> &middot; '
    '<a href="/ko/faq/">FAQ</a></div>')
body.append('<div class="ewd-wacta" style="max-width:760px;margin:26px auto;padding:18px 20px;background:#fff;'
    'border:1px solid rgba(43,28,16,.12);border-radius:14px;text-align:center">'
    '<p style="margin:0 0 10px;font-weight:700">하얀 사막으로 떠날 준비가 되셨나요? 왓츠앱으로 문의하세요.</p>'
    '<a data-placement="in-text" href="' + WA + '" rel="noopener" style="display:inline-block;background:#1faa55;'
    'color:#fff;text-decoration:none;padding:12px 26px;border-radius:999px;font-weight:700">왓츠앱으로 예약</a></div>')
body.append('</div>')

cfg = {
    'url': URL,
    'title': '카이로 출발 사막 투어, 정직하게 비교',
    'desc': '반나절 와디데글라부터 나흘 시와까지, 카이로에서 갈 수 있는 사막 여행 다섯 가지. 거리, 기간, 누구에게 맞는지, 그리고 저희 여행이 맞지 않는 경우까지.',
    'og_image': 'https://explorewhitedesert.com/img/chalk-vista.webp',
    'ld_headline': '카이로 출발 사막 투어, 정직하게 비교합니다',
    'ld_desc': '카이로에서 갈 수 있는 사막 여행 다섯 가지를 거리와 기간, 대상으로 비교합니다. 하얀 사막이 맞지 않는 경우도 포함합니다.',
    'hreflang': [('ko', URL), ('en', EN), ('en-US', EN), ('en-GB', EN), ('en-AU', EN), ('x-default', EN)],
    'faq': [
        ('카이로에서 가장 좋은 사막 투어는 무엇인가요?', '이틀이면 하얀 사막입니다. 사람들이 이집트까지 와서 보는 풍경이고, 밤이 핵심입니다. 하루면 파이윰, 나흘 이상이면 시와입니다.'),
        ('카이로에서 하루로 사막을 볼 수 있나요?', '네, 두 시간 거리의 파이윰이나 도시 외곽 와디데글라에서 반나절이면 가능합니다. 하얀 사막은 당일치기가 아닙니다. 570km이고 가장 좋은 순간은 밤에 옵니다.'),
        ('카이로에서 가장 가까운 사막은 어디인가요?', '도시 남쪽 끝의 와디데글라입니다. 그다음이 약 100km의 파이윰, 370km의 바하리야 오아시스, 750km의 시와 순서입니다.'),
    ],
    'body': '\n'.join(body),
    'cite': '',
}
json.dump(cfg, open('/tmp/ko4.json', 'w', encoding='utf-8'), ensure_ascii=False)
print('ok', len(cfg['body']))
