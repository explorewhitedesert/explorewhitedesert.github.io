#!/usr/bin/env python3
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _shared import TH, TD, TDB, TBL, hero

URL = 'https://explorewhitedesert.com/ko/guides/hayan-sagmak-okineun-siwa/'
EN = 'https://explorewhitedesert.com/guides/white-desert-or-siwa/'
WA = 'https://wa.me/201278220004?text=%EC%95%88%EB%85%95%ED%95%98%EC%84%B8%EC%9A%94.%20%EC%B9%B4%EC%9D%B4%EB%A1%9C%20%EC%B6%9C%EB%B0%9C%20%ED%99%94%EC%9D%B4%ED%8A%B8%20%EB%8D%B0%EC%A0%80%ED%8A%B8%20%ED%88%AC%EC%96%B4%EC%97%90%20%EB%8C%80%ED%95%B4%20%EB%AC%B8%EC%9D%98%ED%95%98%EA%B3%A0%20%EC%8B%B6%EC%8A%B5%EB%8B%88%EB%8B%A4.'

ASK = ('<div class="ewd-ask" style="max-width:760px;margin:20px auto;padding:14px 18px;background:#fff;'
       'border:1px solid rgba(43,28,16,.12);border-radius:14px;text-align:center">'
       '<span style="font-weight:700">질문이 있으신가요? 왓츠앱으로 문의하세요</span> '
       '<a data-placement="in-text" href="' + WA + '" rel="noopener" style="color:#1faa55;font-weight:700;'
       'text-decoration:none">왓츠앱으로 문의 &rarr;</a>'
       '<span style="color:#5a5044;font-size:.9rem;display:block;margin-top:4px">왓츠앱으로 답변드립니다. '
       '<span class="ewd-copy" data-num="+201278220004" style="cursor:pointer;text-decoration:underline dotted">'
       '+20 127 822 0004</span></span></div>')

WAINLINE = ('<p class="wa-inline" style="text-align:center;margin:24px 0 4px"><a data-placement="in-text" href="' + WA + '" '
            'rel="noopener" style="display:inline-block;background:#1faa55;color:#fff;text-decoration:none;'
            'padding:10px 22px;border-radius:999px;font-weight:700;font-size:.95rem">왓츠앱으로 문의 &rarr;</a></p>')

def our_pick_ko(concession, heading='2일 일정이라면 저희 추천: 하얀 사막'):
    return ('<div class="ewd-pick" style="max-width:760px;margin:34px auto 0;padding:20px 22px;background:#fff;'
            'border:1px solid rgba(43,28,16,.12);border-left:4px solid #c1561f;border-radius:14px">'
            '<h2 style="font-size:1.15rem;margin:0 0 10px">' + heading + '</h2>'
            '<p style="margin:0 0 8px">저희가 직접 운영하는 여행이니 판결이 아니라 저희 주장으로 읽어 주세요.</p>'
            '<ul style="margin:0 0 10px 20px">'
            '<li>저희는 여행사가 아니라 운영사입니다. 바위티의 한 베두인 팀이 카이로 픽업부터 캠프까지 전부 진행합니다.</li>'
            '<li>기사와 가이드는 바하리야 출신이며 이 길을 오래 다뤄 왔습니다.</li>'
            '<li>예약금도 카드도 없습니다. 왓츠앱으로 날짜를 잡고 여행 후에 지불하며, 날짜 전에는 언제든 무료로 취소할 수 있습니다.</li>'
            '<li>트립어드바이저 평점 5.0, 리뷰 16개(공개 페이지 기준).</li>'
            '</ul>'
            '<p style="margin:0;color:#5a5044"><b>다른 선택이 정말 더 맞는 경우:</b> ' + concession + '</p>'
            '</div>')

def cards(items):
    out = '<div class="cards">'
    for href, rel, alt, w, h, title, blurb in items:
        stem, ext = rel.rsplit('.', 1)
        srcs = []
        for suf, width in (('-480', 480), ('-780', 780)):
            cand = '%s%s.%s' % (stem, suf, ext)
            if os.path.exists('/tmp/w/repo' + cand):
                srcs.append('%s %dw' % (cand, width))
        srcs.append('%s %dw' % (rel, w))
        out += ('<a class="card" href="%s"><img srcset="%s" sizes="(max-width:760px) 46vw, 25vw" width="%d" height="%d" '
                'src="%s" alt="%s" loading="lazy"><div class="b"><h3>%s</h3><p>%s</p></div></a>'
                % (href, ', '.join(srcs), w, h, rel, alt, title, blurb))
    return out + '</div>'

body = []
body.append('<div class="wrap">')
body.append('<div class="crumbs"><a href="/ko/">홈</a> &rsaquo; <a href="/ko/guides/">가이드</a> &rsaquo; 하얀 사막 또는 시와</div>')
body.append(hero('/img/chalk-sunset-wide-1200.webp', '해질녘 하얀 사막의 백악 지형', 1200, 920))
body.append('<h1>하얀 사막 또는 시와: 어떤 사막 여행이 맞을까요?</h1>')
body.append('<p class="meta">Explore White Desert &middot; 2026년 12월</p>')
body.append('<p class="lede">두 여행은 같은 여행의 두 가지 버전이 아니라 서로 다른 여행입니다. 하얀 사막은 카이로에서 출발하는 1박 2일 코스로 백악 지형이 이어지는 사막으로 들어가고, 시와는 샘과 소금 호수, 알렉산더 대왕이 신탁을 들었던 신전이 있는 오아시스 마을로 가는 4일 여행입니다. 선택은 며칠이 있는지, 도착해서 무엇을 하고 싶은지에 달려 있습니다.</p>')
body.append(ASK)
body.append(WAINLINE)

body.append('<h2>한 줄 요약</h2>')
body.append(TBL + '<thead><tr><th style="%s"></th><th style="%s">하얀 사막</th><th style="%s">시와</th></tr></thead><tbody>' % (TH, TH, TH)
    + '<tr><td style="%s">카이로에서 거리</td><td style="%s">약 570km, 바하리야까지 370km</td><td style="%s">도로로 약 750km</td></tr>' % (TDB, TD, TD)
    + '<tr><td style="%s">편도 이동 시간</td><td style="%s">4~5시간</td><td style="%s">9~10시간</td></tr>' % (TDB, TD, TD)
    + '<tr><td style="%s">필요한 기간</td><td style="%s">1박 2일</td><td style="%s">3박 4일</td></tr>' % (TDB, TD, TD)
    + '<tr><td style="%s">숙소</td><td style="%s">백악 사이 캠프의 텐트</td><td style="%s">오아시스의 호텔, 로지, 에코캠프</td></tr>' % (TDB, TD, TD)
    + '<tr><td style="%s">기억에 남는 것</td><td style="%s">백악의 일몰과 일출, 별</td><td style="%s">샘과 소금 호수, 옛 마을</td></tr>' % (TDB, TD, TD)
    + '<tr><td style="%s">어울리는 여행</td><td style="%s">짧은 일정, 풍경과 캠핑</td><td style="%s">여유 있는 일정, 오아시스 마을</td></tr>' % (TDB, TD, TD)
    + '</tbody></table>')

body.append('<h2>하얀 사막은 어떤 곳인가요</h2>')
body.append('<p>하얀 사막은 바하리야와 파라프라 사이 서부 사막의 국립공원입니다. 바람이 백악을 깎아 버섯과 아치, 이집트 어디에서도 볼 수 없는 형태를 만들었습니다. 카이로에서 고속도로로 약 370km를 달려 바하리야에 도착한 뒤 4x4로 공원에 들어갑니다. 총 570km, 편도 4~5시간입니다.</p>')
body.append('<p>저희 투어는 이 여정을 2일로 진행합니다. 아침에 카이로에서 픽업한 뒤 검은 사막, 차가운 샘, 크리스털 마운틴, 아가바트 계곡을 지나 백악 사이 캠프에서 하룻밤을 보냅니다. 텐트와 매트리스, 두꺼운 담요가 준비되어 있고 전용 화장실 텐트가 조금 떨어져 있습니다. 둘째 날은 일출과 아침 빛의 백악을 보고 저녁에 카이로로 돌아옵니다. 호텔이 아니라 캠프이며, 바로 그 점이 이 여행의 핵심입니다.</p>')

body.append('<h2>시와는 어떤 곳인가요</h2>')
body.append('<p>시와는 리비아 국경에 가까운 서쪽 끝의 오아시스 마을로 해발 약 18m 아래에 있습니다. 캠프가 아니라 사람이 사는 마을입니다. 샘 주변의 야자수와 올리브, 가운데의 흙과 소금으로 지은 샬리 요새, 그리고 기원전 331년 알렉산더 대왕이 아문의 아들로 선포된 아구르미의 신탁 신전이 있습니다. 주변에는 떠오르는 소금 호수, 클레오파트라 샘, 대모래사막 가장자리의 비르와헤드 온천, 샌드보딩을 할 수 있는 모래언덕이 있습니다.</p>')
body.append('<p>문제는 이동입니다. 도로로 약 750km, 북서쪽으로 엘알라메인까지 간 뒤 해안도로를 따라 마르사마트루흐로, 다시 남쪽으로 300km를 내려갑니다. 편도 9시간, 휴식 포함 10시간입니다. 대부분의 명소는 시장 광장에서 몇 킬로미터 안에 있지만 소금 호수는 차가, 모래언덕은 4x4가 필요합니다.</p>')
body.append(WAINLINE)

body.append('<h2>시와가 더 나은 경우</h2>')
body.append('<ul>'
    '<li><b>물을 원할 때.</b> 샘과 소금 호수가 시와의 이유이며, 하얀 사막에는 그런 것이 없습니다.</li>'
    '<li><b>나흘 이상 있을 때.</b> 그보다 짧으면 대부분의 시간을 차 안에서 보냅니다.</li>'
    '<li><b>고대 유적을 보고 싶을 때.</b> 아구르미의 신탁 신전은 사진 찍는 곳이 아니라 실제 유적입니다.</li>'
    '<li><b>땅에서 자고 싶지 않을 때.</b> 시와에는 호텔과 에코 로지가 있고, 하얀 사막에는 텐트가 있습니다.</li>'
    '<li><b>걸어 다닐 마을이 필요할 때.</b> 식사하고 대추와 올리브를 살 수 있는 곳입니다.</li>'
    '<li><b>이미 서쪽에 있을 때.</b> 알렉산드리아나 북부 해안 일정이 있다면 시와는 같은 길 위에 있습니다.</li>'
    '</ul>')

body.append('<h2>하얀 사막이 더 나은 경우</h2>')
body.append('<ul>'
    '<li><b>이틀이 있을 때.</b> 카이로와 귀국 항공편 사이에 들어가는 사막 여행입니다.</li>'
    '<li><b>풍경을 원할 때.</b> 백악 지형이 이 지역의 이유입니다.</li>'
    '<li><b>캠핑과 별을 원할 때.</b> 사방에 도시 불빛이 없는 밤하늘입니다.</li>'
    '<li><b>사진을 원할 때.</b> 일몰, 모닥불, 별, 일출을 하룻밤에 담습니다.</li>'
    '<li><b>이동을 줄이고 싶을 때.</b> 편도 4~5시간으로, 9~10시간보다 짧습니다.</li>'
    '</ul>')

body.append('<h2>둘 다 한 번에 가능할까요?</h2>')
body.append('<p>순환 코스로는 어렵습니다. 바하리야와 시와를 잇는 길은 검문소가 있는 빈 사막을 지나며, 관광 차량이 쓰는 길이 아닙니다. 영국 외무부 여행 권고도 마르사마트루흐에서 시와로 가는 길과 오아시스 마을을 다루고, 바하리야 쪽 길은 다루지 않습니다. 모든 시와 여행은 해안으로 올라갔다가 다시 남쪽으로 내려가는 먼 길을 갑니다. 그래서 둘 다 하려면 카이로를 사이에 둔 두 개의 별도 여행이 됩니다.</p>')
body.append('<p>일주일이 있다면 잘 맞습니다. 하얀 사막을 먼저, 카이로에서 하룻밤, 그다음 시와. 이틀 혹은 사흘이라면 하얀 사막이 맞습니다.</p>')

body.append('<h2>이동, 솔직하게</h2>')
body.append('<p>카이로에서 바하리야까지는 길이 좋은 사막 고속도로이고 중간에 휴게소가 있어 한 번 쉽니다. 카이로 교통 상황에 따라 4~5시간입니다.</p>')
body.append('<p>카이로에서 시와까지는 하루입니다. 엘알라메인까지 유료 고속도로, 마르사마트루흐를 지나는 해안도로, 그다음 남쪽으로 긴 빈 길이 이어지며 중간쯤 카페 하나 말고는 거의 없습니다. 다녀온 사람들은 대개 이 이동이 여행의 일부이자, 이틀이 아니라 나흘을 머물러야 하는 이유라고 말합니다.</p>')

body.append('<h2>자주 묻는 질문</h2>')
body.append('<h3 style="font-size:1.1rem;margin:22px 0 4px">시와가 하얀 사막보다 좋은가요?</h3>')
body.append('<p>비교할 수 있는 곳이 아닙니다. 시와는 샘과 역사가 있는 마을이고, 하얀 사막은 캠핑하는 풍경입니다. 수영하고 마을을 걷고 싶다면 시와, 백악 지형과 별 아래의 밤을 원한다면 하얀 사막입니다.</p>')
body.append('<h3 style="font-size:1.1rem;margin:22px 0 4px">시와를 카이로에서 당일치기로 다녀올 수 있나요?</h3>')
body.append('<p>아니요. 편도 약 750km라 당일치기는 오아시스에서 몇 시간을 보내기 위해 차에서 16시간을 보내는 일입니다. 최소 3박이 합리적입니다.</p>')
body.append('<h3 style="font-size:1.1rem;margin:22px 0 4px">시와에는 며칠이 필요할까요?</h3>')
body.append('<p>편하게 다니려면 나흘, 긴 이동을 연달아 감수한다면 사흘입니다. 그중 이틀은 거의 이동입니다.</p>')
body.append('<h3 style="font-size:1.1rem;margin:22px 0 4px">시와와 하얀 사막을 함께 갈 수 있나요?</h3>')
body.append('<p>카이로에서 하룻밤을 사이에 둔 두 개의 여행으로만 가능합니다. 바하리야와 시와를 잇는 직행 도로는 관광 차량이 쓰는 길이 아니기 때문입니다. 일주일을 잡으세요.</p>')
body.append('</div>')

body.append(our_pick_ko('나흘 이상 있고 샘과 소금 호수, 걸어 다닐 마을을 원한다면 시와가 더 나은 여행입니다.'))

body.append('<div class="wrap"><div class="cta"><h2>이틀이면 하얀 사막에 충분합니다</h2>\n'
    '<p style="color:#d8cfc4">카이로 어디서든 픽업, 백악 사이에서의 하룻밤, 다음 날 저녁 귀환. 모든 내용은 왓츠앱으로 서면 확인됩니다.</p>\n'
    '<a data-placement="in-text" class="btn" href="' + WA + '" rel="noopener">왓츠앱으로 문의</a>'
    '<a class="btn btn2" href="/ko/hayan-sagmak-safari-2il/">전체 일정 보기</a></div></div>')

body.append('<div class="wrap"><h2>다른 가이드</h2>')
body.append(cards([
    ('/ko/guides/hayan-sagmak-dangil-vs-1bag/', '/img/tent-sunset.webp', '해질녘 하얀 사막의 텐트', 846, 1128,
     '당일치기 아니면 1박?', '당일치기가 놓치는 것과 하룻밤이 핵심인 이유.'),
    ('/ko/guides/cairo-hayan-sagmak-ganeun-gil/', '/img/black-landcruiser-valley-overlook.webp', '계곡 위 능선의 4x4', 900, 1200,
     '카이로에서 하얀 사막까지', '구간별 이동과 공원으로 들어가는 두 가지 길.'),
    ('/ko/guides/hayan-sagmak-choejeok-sigi/', '/img/camp-sunrise.webp', '하얀 사막의 일출과 텐트', 1080, 1350,
     '가장 좋은 시기', '계절에 따라 여행이 어떻게 달라지는지, 달마다.'),
]))
body.append('</div>')

body.append('<div class="wrap">')
body.append('<aside class="cite-us" style="margin-top:36px;background:#fffdf9;border:1px solid #e5dccf;border-radius:14px;padding:18px 20px">\n'
    '<h2 style="font-size:1.05rem;margin:0 0 8px">이 가이드 인용하기</h2>\n'
    '<p style="font-size:.9rem;color:#5a5044;margin:0 0 10px">하얀 사막에 대해 쓰시나요? 원문 링크와 함께 이 가이드를 인용하셔도 됩니다:</p>\n'
    '<textarea readonly onclick="this.select()" style="width:100%;font:12px/1.5 monospace;padding:10px;border:1px solid #e5dccf;border-radius:8px;background:#f7f1e7" rows="2">'
    '&lt;a href=&quot;' + URL + '&quot;&gt;하얀 사막 또는 시와: 어떤 사막 여행이 맞을까요? - Explore White Desert&lt;/a&gt;</textarea>\n</aside>')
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
    'title': '하얀 사막 또는 시와? 카이로 출발 사막 여행 선택',
    'desc': '시와는 카이로에서 약 750km, 나흘이 필요합니다. 하얀 사막은 570km에 이틀. 각 여행이 주는 것과 어떤 경우에 더 맞는지 정직하게 비교합니다.',
    'og_image': 'https://explorewhitedesert.com/img/chalk-sunset-wide-1200.webp',
    'ld_headline': '하얀 사막 또는 시와: 어떤 사막 여행이 맞을까요?',
    'ld_desc': '카이로 출발 사막 여행 두 가지를 정직하게 비교합니다. 하얀 사막은 2일, 시와는 4일. 각 여행이 주는 것과 이동 시간.',
    'hreflang': [('ko', URL), ('en', EN), ('en-US', EN), ('en-GB', EN), ('en-AU', EN), ('x-default', EN)],
    'faq': [
        ('시와가 하얀 사막보다 좋은가요?', '비교할 수 있는 곳이 아닙니다. 시와는 샘과 역사가 있는 마을이고, 하얀 사막은 캠핑하는 풍경입니다. 수영하고 마을을 걷고 싶다면 시와, 백악 지형과 별 아래의 밤을 원한다면 하얀 사막입니다.'),
        ('시와를 카이로에서 당일치기로 다녀올 수 있나요?', '아니요. 편도 약 750km라 당일치기는 오아시스에서 몇 시간을 보내기 위해 차에서 16시간을 보내는 일입니다. 최소 3박이 합리적입니다.'),
        ('시와에는 며칠이 필요할까요?', '편하게 다니려면 나흘, 긴 이동을 연달아 감수한다면 사흘입니다. 그중 이틀은 거의 이동입니다.'),
        ('시와와 하얀 사막을 함께 갈 수 있나요?', '카이로에서 하룻밤을 사이에 둔 두 개의 여행으로만 가능합니다. 바하리야와 시와를 잇는 직행 도로는 관광 차량이 쓰는 길이 아니기 때문입니다. 일주일을 잡으세요.'),
    ],
    'body': '\n'.join(body),
    'cite': '',
}
json.dump(cfg, open('/tmp/ko1.json', 'w', encoding='utf-8'), ensure_ascii=False)
print('ok', len(cfg['body']))
