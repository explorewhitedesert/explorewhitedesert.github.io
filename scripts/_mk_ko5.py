#!/usr/bin/env python3
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _shared import TH, TD, TDB, TBL, hero
from _mk_ko1 import our_pick_ko, ASK, WAINLINE, WA, cards

URL = 'https://explorewhitedesert.com/ko/guides/hayan-sagmak-gyeoul-yeohaeng/'
EN = 'https://explorewhitedesert.com/guides/white-desert-in-winter/'

body = []
body.append('<div class="wrap">')
body.append('<div class="crumbs"><a href="/ko/">홈</a> &rsaquo; <a href="/ko/guides/">가이드</a> &rsaquo; 겨울의 하얀 사막</div>')
body.append(hero('/img/campfire-night.webp', '하얀 사막의 밤, 모닥불과 텐트', 1200, 1593))
body.append('<h1>겨울의 하얀 사막: 추위가 여행을 실제로 어떻게 바꾸는가</h1>')
body.append('<p class="meta">Explore White Desert &middot; 2026년 12월</p>')
body.append('<p class="lede">겨울은 모두가 예약하는 계절이고, 추위는 해가 진 뒤에야 비로소 실감하는 것입니다. 여행을 망치지는 않지만 여행의 모양을 바꿉니다. 언제 걷고, 언제 먹고, 저녁이 얼마나 긴지. 12월에서 2월 사이에 실제로 일어나는 일입니다.</p>')
body.append(ASK)
body.append(WAINLINE)

body.append('<h2>알아야 할 두 가지 온도</h2>')
body.append(TBL + '<thead><tr><th style="%s"></th><th style="%s">겨울의 하얀 사막</th></tr></thead><tbody>' % (TH, TH)
    + '<tr><td style="%s">낮</td><td style="%s">맑고 온화합니다. 1월에 약 20C, 12월과 2월은 더 따뜻합니다. 한낮에는 반팔이면 충분합니다.</td></tr>' % (TDB, TD)
    + '<tr><td style="%s">해가 진 뒤</td><td style="%s">빠르게 떨어집니다. 1월 밤은 5~7C이고 한파에는 더 낮습니다. 일출 전 텐트에 서리가 낄 수 있습니다.</td></tr>' % (TDB, TD)
    + '<tr><td style="%s">비</td><td style="%s">거의 없습니다. 겨울 하늘이 가장 맑아서 사진가들이 이때 옵니다.</td></tr>' % (TDB, TD)
    + '</tbody></table>')

body.append('<h2>추위가 바꾸는 것들</h2>')
body.append('<p><b>하루의 방향이 뒤집힙니다.</b> 여름에는 해를 피하지만 겨울에는 해를 따라갑니다. 한낮이 일 년 중 걷기 가장 좋은 시간이고, 백악은 밝고 공기는 맑습니다. 바람을 막은 그늘은 오히려 더 춥습니다. 6월에는 힘들었을 지형 사이의 산책이 1월에는 쉽습니다.</p>')
body.append('<p><b>저녁이 일찍 시작됩니다.</b> 겨울 낮은 짧아서 빛이 사라지기 전에 캠프가 완성되고, 하늘이 아직 변하는 동안 불가에 앉아 있게 됩니다. 저녁은 생각보다 이르고, 앞에 놓인 밤은 깁니다.</p>')
body.append('<p><b>추위는 서서히가 아니라 갑자기 옵니다.</b> 해가 지는 순간부터 떨어지고, 바람이 있으면 체감은 더 sharp합니다. 효과적인 규칙은 하나입니다. 추워진 뒤가 아니라 해가 지기 전에 재킷을 입으세요. 모자 하나가 스웨터 하나보다 낫습니다.</p>')
body.append('<p><b>아침은 젖고 춥습니다.</b> 텐트에 서리, 밖에 둔 신발은 차갑고, 밖에서 잔 휴대폰은 말을 듣지 않습니다. 신발은 텐트 안으로, 휴대폰은 주머니로. 일출은 일어날 가치가 있고 차는 이미 올라가 있습니다.</p>')
body.append('<p><b>차가운 샘은 정말 차갑습니다.</b> 들어가는 길에 들르는 곳인데, 겨울에는 상쾌함보다 충격입니다. 즐기신다면 들어가고, 아니면 부끄러움 없이 건너뛰세요. 아무도 세지 않습니다.</p>')
body.append('<p><b>밤이 깁니다.</b> 이 부분이 솔직한 단점입니다. 열세 시간의 어둠은 불과 별과 대화를 좋아하면 훌륭하고, 무언가를 해야 하는 사람에게는 깁니다. 책을 챙기고, 필요한 것은 카이로를 떠나기 전에 내려받으세요. 어차피 그곳에는 신호가 없습니다.</p>')
body.append(WAINLINE)

body.append('<h2>추위가 바꾸지 않는 것</h2>')
body.append('<p>공원은 열려 있고 투어는 겨울 내내 운영됩니다. 무엇을 취소할 비도 없고, 낮은 일 년 중 걷기 가장 편하며, 하늘은 가장 맑습니다. 12월에서 2월이 성수기인 데는 이유가 있습니다.</p>')
body.append('<p>달라지는 것은 짐입니다. 겨울은 짐 목록이 중요한 유일한 계절입니다. 진짜 재킷, 모자, 따뜻한 양말, 저녁용 신발. 전체 목록은 <a href="/ko/guides/hayan-sagmak-gyeoul-ot/">겨울 옷 안내</a>에 있습니다.</p>')

body.append('<h2>캠프에서 저희가 하는 일</h2>')
body.append('<p>텐트는 도착 전에 바람을 막는 자리에 세워집니다. 안에는 매트리스와 두꺼운 담요가 있고 원하면 추가 담요도 있습니다. 저녁은 캠프의 불에 지어지고, 불은 저녁 내내 유지되며, 앉은 지 1분이면 뜨거운 베두인 차가 손에 있습니다. 원정 장비가 필요한 것이 아니라 겹쳐 입는 것이 필요합니다.</p>')
body.append('<p>달을 고르신다면 각 달의 정직한 비교는 <a href="/ko/guides/hayan-sagmak-choejeok-sigi/">가장 좋은 시기</a>에 있습니다. 1월이 가장 춥고 맑고, 12월은 낮이 가장 짧고, 2월은 셋 중 가장 온화합니다.</p>')

body.append('<h2>자주 묻는 질문</h2>')
body.append('<h3 style="font-size:1.1rem;margin:22px 0 4px">겨울 밤 하얀 사막은 얼마나 추운가요?</h3>')
body.append('<p>가장 추운 1월에 5~7C이고 한파에는 더 낮습니다. 일출 전 텐트에 서리가 낄 수 있습니다. 12월과 2월은 보통 조금 더 온화합니다.</p>')
body.append('<h3 style="font-size:1.1rem;margin:22px 0 4px">침낭이 필요한가요?</h3>')
body.append('<p>아니요. 캠프에 매트리스와 두꺼운 담요, 침낭이 있습니다. 저녁용 따뜻한 옷을 챙기세요. 대부분이 이 부분을 과소평가합니다.</p>')
body.append('<h3 style="font-size:1.1rem;margin:22px 0 4px">겨울이 하얀 사막에 가장 좋은 시기인가요?</h3>')
body.append('<p>대부분에게는 그렇습니다. 편한 낮, 맑은 하늘, 최고의 별 관측. 대가는 추운 밤과 짧은 낮입니다. 추위를 싫어한다면 봄과 가을의 밤이 더 온화합니다.</p>')
body.append('<h3 style="font-size:1.1rem;margin:22px 0 4px">겨울에 비가 오나요?</h3>')
body.append('<p>거의 오지 않습니다. 비가 오면 이야기할 정도로 드물고, 와도 공원이 닫히지 않습니다.</p>')
body.append('</div>')

body.append(our_pick_ko('추위를 싫어한다면 봄과 가을의 밤이 더 온화합니다. 대신 하늘은 겨울만큼 맑지 않습니다.'))

body.append('<div class="wrap"><div class="cta"><h2>겨울이 이 여행의 계절입니다</h2>\n'
    '<p style="color:#d8cfc4">카이로 출발 1박 2일, 캠프에서의 하룻밤, 모든 내용은 출발 전 왓츠앱으로 서면 확인됩니다.</p>\n'
    '<a data-placement="in-text" class="btn" href="' + WA + '" rel="noopener">왓츠앱으로 문의</a>'
    '<a class="btn btn2" href="/ko/hayan-sagmak-safari-2il/">전체 일정 보기</a></div></div>')

body.append('<div class="wrap"><h2>다른 가이드</h2>')
body.append(cards([
    ('/ko/guides/hayan-sagmak-gyeoul-ot/', '/img/campfire-kettle-night.webp', '하얀 사막의 밤, 불 위의 주전자', 1205, 1600,
     '겨울 옷 안내', '겹쳐 입는 방법과 두고 가도 되는 것들.'),
    ('/ko/guides/hayan-sagmak-choejeok-sigi/', '/img/camp-sunrise.webp', '하얀 사막의 일출과 텐트', 1080, 1350,
     '가장 좋은 시기', '1월부터 12월까지 각 달이 어떤지.'),
    ('/ko/guides/hayan-sagmak-okineun-siwa/', '/img/chalk-sunset-wide-1200.webp', '해질녘 하얀 사막의 백악 지형', 1200, 920,
     '하얀 사막 또는 시와?', '이틀 대 나흘, 그리고 시와가 나은 경우.'),
]))
body.append('</div>')

body.append('<div class="wrap">')
body.append('<aside class="cite-us" style="margin-top:36px;background:#fffdf9;border:1px solid #e5dccf;border-radius:14px;padding:18px 20px">\n'
    '<h2 style="font-size:1.05rem;margin:0 0 8px">이 가이드 인용하기</h2>\n'
    '<p style="font-size:.9rem;color:#5a5044;margin:0 0 10px">하얀 사막에 대해 쓰시나요? 원문 링크와 함께 이 가이드를 인용하셔도 됩니다:</p>\n'
    '<textarea readonly onclick="this.select()" style="width:100%;font:12px/1.5 monospace;padding:10px;border:1px solid #e5dccf;border-radius:8px;background:#f7f1e7" rows="2">'
    '&lt;a href=&quot;' + URL + '&quot;&gt;겨울의 하얀 사막: 추위가 여행을 어떻게 바꾸는가 - Explore White Desert&lt;/a&gt;</textarea>\n</aside>')
body.append('<div class="ewd-plan" style="max-width:760px;margin:26px auto;padding:16px 20px;background:#fff;'
    'border:1px solid rgba(43,28,16,.12);border-radius:14px"><b>여행 계획:</b> '
    '<a href="/ko/hayan-sagmak-safari-2il/">카이로 출발 하얀 사막 1박 2일</a> &middot; '
    '<a href="/ko/guides/hayan-sagmak-gyeoul-ot/">겨울 옷 안내</a> &middot; '
    '<a href="/ko/faq/">FAQ</a></div>')
body.append('<div class="ewd-wacta" style="max-width:760px;margin:26px auto;padding:18px 20px;background:#fff;'
    'border:1px solid rgba(43,28,16,.12);border-radius:14px;text-align:center">'
    '<p style="margin:0 0 10px;font-weight:700">하얀 사막으로 떠날 준비가 되셨나요? 왓츠앱으로 문의하세요.</p>'
    '<a data-placement="in-text" href="' + WA + '" rel="noopener" style="display:inline-block;background:#1faa55;'
    'color:#fff;text-decoration:none;padding:12px 26px;border-radius:999px;font-weight:700">왓츠앱으로 예약</a></div>')
body.append('</div>')

cfg = {
    'url': URL,
    'title': '겨울의 하얀 사막: 추위가 여행을 어떻게 바꾸는가',
    'desc': '낮은 온화하고 밤은 5~7C, 저녁은 깁니다. 추위가 여행에서 바꾸는 것과 바꾸지 않는 것, 그리고 캠프가 대응하는 방식.',
    'og_image': 'https://explorewhitedesert.com/img/campfire-night.webp',
    'ld_headline': '겨울의 하얀 사막: 추위가 여행을 실제로 어떻게 바꾸는가',
    'ld_desc': '겨울 하얀 사막 여행에서 달라지는 것: 온화한 낮, 5~7C의 밤, 이른 일몰, 긴 저녁과 캠프의 대비.',
    'hreflang': [('ko', URL), ('en', EN), ('en-US', EN), ('en-GB', EN), ('en-AU', EN), ('x-default', EN)],
    'faq': [
        ('겨울 밤 하얀 사막은 얼마나 추운가요?', '가장 추운 1월에 5~7C이고 한파에는 더 낮습니다. 일출 전 텐트에 서리가 낄 수 있습니다. 12월과 2월은 보통 조금 더 온화합니다.'),
        ('침낭이 필요한가요?', '아니요. 캠프에 매트리스와 두꺼운 담요, 침낭이 있습니다. 저녁용 따뜻한 옷을 챙기세요. 대부분이 이 부분을 과소평가합니다.'),
        ('겨울이 하얀 사막에 가장 좋은 시기인가요?', '대부분에게는 그렇습니다. 편한 낮, 맑은 하늘, 최고의 별 관측. 대가는 추운 밤과 짧은 낮입니다. 추위를 싫어한다면 봄과 가을의 밤이 더 온화합니다.'),
        ('겨울에 비가 오나요?', '거의 오지 않습니다. 비가 오면 이야기할 정도로 드물고, 와도 공원이 닫히지 않습니다.'),
    ],
    'body': '\n'.join(body),
    'cite': '',
}
json.dump(cfg, open('/tmp/ko5.json', 'w', encoding='utf-8'), ensure_ascii=False)
print('ok', len(cfg['body']))
