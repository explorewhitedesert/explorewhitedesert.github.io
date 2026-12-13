#!/usr/bin/env python3
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _shared import TH, TD, TDB, TBL, hero
from _mk_ko1 import our_pick_ko, ASK, WAINLINE, WA, cards

URL = 'https://explorewhitedesert.com/ko/guides/hayan-sagmak-tueo-eopche-seontaek/'
EN = 'https://explorewhitedesert.com/guides/how-to-choose-white-desert-operator/'

body = []
body.append('<div class="wrap">')
body.append('<div class="crumbs"><a href="/ko/">홈</a> &rsaquo; <a href="/ko/guides/">가이드</a> &rsaquo; 투어 업체 선택</div>')
body.append(hero('/img/guests-landcruiser.webp', '하얀 사막에서 4x4와 캠핑 장비를 앞에 둔 게스트들', 928, 1238))
body.append('<h1>하얀 사막 투어 업체를 고르는 법, 그리고 나쁜 업체를 알아보는 법</h1>')
body.append('<p class="meta">Explore White Desert &middot; 2026년 12월</p>')
body.append('<p class="lede">하얀 사막 투어는 거의 모두 왓츠앱으로 팔립니다. 출발 당일 아침에야 처음 만나는 사람과 거래하는 셈입니다. 이곳에서는 흔한 일이고, 그래서 아래 다섯 가지 질문이 웹사이트의 사진보다 중요합니다.</p>')
body.append(ASK)
body.append(WAINLINE)

body.append('<h2>결정하는 다섯 가지 질문</h2>')
body.append('<p>무엇이든 지불하기 전에 물어보고, 답이 얼마나 구체적인지 들으세요. 매주 투어를 운영하는 팀은 망설이지 않고 답합니다. 중개업자는 말을 흐리거나 회사 이름만 냅니다.</p>')
body.append('<ol>'
    '<li><b>누가 운전하고, 그 사람이 가이드인가요?</b> 현지 팀은 이름을 대고 같은 사람이라고 말합니다. 기사와 가이드가 서로 다른 회사 소속이라면 사막에서 누가 결정권을 갖는지 물으세요.</li>'
    '<li><b>허가증은 누구 이름으로, 어디를 통해 나오나요?</b> 바하리야의 투어는 지역 관광협회가 등록된 가이드와 차량에 발급하는 허가로 운영됩니다. 어느 협회인지, 검문소에서 무엇을 요구하는지 물으세요. 자세한 내용은 <a href="/ko/guides/hayan-sagmak-tueo-yeyag/">예약 안내</a>에 있습니다.</li>'
    '<li><b>캠프에는 정확히 무엇이 있나요?</b> 텐트, 매트리스, 담요, 저녁, 물, 아침, 그리고 가이드가 밤에 함께 있는지. 진짜 답은 되묻지 않아도 전부 들어 있습니다.</li>'
    '<li><b>차량은 무엇이고 몇 명이 타나요?</b> 4x4에는 좌석 수가 정해져 있습니다. 싼 투어가 싼 이유가 여기 있습니다. 7인승 차에 8명이 타는 식입니다.</li>'
    '<li><b>언제 지불하나요?</b> 바하리야에서는 여행 후에 지불하는 것이 관례입니다. 몇 주 전에 전액을 요구하면 무엇에 대한 돈이고 누가 받는지 물으세요.</li>'
    '</ol>')

body.append('<h2>경계해야 할 신호</h2>')
body.append('<ul>'
    '<li><b>다른 모든 견적보다 훨씬 낮은 가격.</b> 차, 음식, 공원에서의 시간, 허가 중 무언가가 작아진 것입니다.</li>'
    '<li><b>전액 선입금</b>을 요구하는데 다른 곳은 여행 후에 정산할 때.</li>'
    '<li><b>이름 없이 페이지만 있는 경우.</b> 사진만 있는 인스타그램 계정이 "누가 운전하나요"에 답하지 못한다면, 책임을 물을 대상이 없습니다.</li>'
    '<li><b>허가를 한 번도 언급하지 않고</b> 일정을 "원하는 대로"라고만 하는 경우. 가장 심각한 신호입니다. 허가를 말하지 않는 업체는 해 본 적이 없거나 무언가를 건너뛸 계획입니다.</li>'
    '<li><b>만들어진 희소성.</b> 세 달 뒤 날짜에 "텐트 하나 남았다"고 하는 것은, 정원이 정해지지 않은 사막에서는 의미가 없습니다.</li>'
    '<li><b>자기 사진이 아닌 사진.</b> 하나를 이미지 역검색으로 확인하세요. 사람도 차도 캠프도 없는 스톡 사진이 단서입니다.</li>'
    '<li><b>최근 3주간 별점 5점뿐인 페이지.</b></li>'
    '</ul>')
body.append(WAINLINE)

body.append('<h2>리뷰를 제대로 읽는 법</h2>')
body.append('<p>평점은 평균이고, 쓸모 있는 부분은 가장 나쁜 리뷰입니다. 별 1~2개 리뷰를 읽고 무엇이 잘못됐는지 보세요. 가이드인지, 차인지, 음식인지, 진행인지. 그다음 리뷰가 한 주에 몰려 있지 않고 몇 달에 걸쳐 있는지, 리뷰를 쓴 사람의 프로필에 다른 리뷰가 있는지 확인하세요.</p>')
body.append('<p>저희는 트립어드바이저에서 5.0, 리뷰 16개입니다. 가장 약한 리뷰까지 직접 읽어 보세요. 누구 것이든 그런 평점만 신뢰할 만합니다.</p>')

body.append('<h2>중개업자와 현지 팀, 실제 차이</h2>')
body.append('<p>카이로의 여행사가 하얀 사막 투어를 파는 것이 사기인 것은 아닙니다. 대부분 바하리야의 팀에 넘기고, 결국 같은 가이드, 같은 차, 같은 캠프를 마진을 더해 받을 수 있습니다. 차이는 무언가 바뀔 때 드러납니다. 날씨, 통제된 도로, 아픈 가이드, 돌아가고 싶어 하는 게스트. 투어를 운영하는 팀은 그 자리에서 결정합니다. 중개업자는 전화를 걸어야 합니다.</p>')
body.append('<p>여행사를 쓸 이유도 분명히 있습니다. 회사 인보이스, 카드 결제, 호텔과 항공이 묶인 패키지, 서른 명 단체. 그런 것이 필요하면 여행사를 쓰세요. 사막 자체를 원한다면 당신을 사막으로 데려가는 사람에게 예약하세요.</p>')

body.append('<h2>저희가 다섯 질문에 답하는 방식</h2>')
body.append(TBL + '<thead><tr><th style="%s">질문</th><th style="%s">저희 답</th></tr></thead><tbody>' % (TH, TH)
    + '<tr><td style="%s">누가 운전하고 안내하나요</td><td style="%s">같은 사람입니다. 바위티 출신 베두인 가이드로 아랍어와 영어를 하며, 밤에 캠프에서 함께 있습니다.</td></tr>' % (TDB, TD)
    + '<tr><td style="%s">허가증</td><td style="%s">지역 관광협회가 등록된 가이드와 차량에 발급합니다. 협회 이름과 가이드 이름을 알려 드립니다. 개인 라이선스 번호는 드릴 수 없습니다. 허가가 그런 방식으로 나오지 않기 때문입니다.</td></tr>' % (TDB, TD)
    + '<tr><td style="%s">캠프</td><td style="%s">도착 전에 세팅된 텐트와 매트리스, 두꺼운 담요, 조금 떨어진 전용 화장실 텐트, 캠프에서 불에 지은 저녁, 하루 종일 물과 차, 일출 시각의 아침.</td></tr>' % (TDB, TD)
    + '<tr><td style="%s">차량</td><td style="%s">사막용 4x4이며, 카이로를 떠나기 전에 인원수를 서면으로 확인합니다.</td></tr>' % (TDB, TD)
    + '<tr><td style="%s">지불</td><td style="%s">선금 없음. 예약금도 카드도 결제 링크도 없습니다. 왓츠앱으로 날짜를 잡고 여행이 끝날 때 정산합니다.</td></tr>' % (TDB, TD)
    + '</tbody></table>')

body.append('<h2>저희가 할 수 없는 것</h2>')
body.append('<p>허가가 그런 방식으로 나오지 않아 라이선스 번호를 보내드릴 수 없습니다. 카드 결제는 받지 않습니다. 서른 명 단체나 회사 인보이스에는 저희가 맞지 않습니다. 그중 하나가 조건이라면 카이로의 정식 여행사가 맞는 선택이며, 사막에서 실망시키기보다 미리 말씀드리는 편이 낫습니다.</p>')

body.append('<h2>자주 묻는 질문</h2>')
body.append('<h3 style="font-size:1.1rem;margin:22px 0 4px">믿을 만한 투어인지 어떻게 알 수 있나요?</h3>')
body.append('<p>다섯 질문으로 알 수 있습니다. 진짜 업체는 누가 운전하는지, 허가가 누구 이름인지, 캠프에 무엇이 있는지, 어떤 차량인지, 언제 지불하는지를 구체적으로 답합니다. 다섯 중 하나라도 흐리면 그것이 답입니다.</p>')
body.append('<h3 style="font-size:1.1rem;margin:22px 0 4px">미리 지불해야 하나요?</h3>')
body.append('<p>바하리야에서는 여행 후 지불이 관례입니다. 몇 주 전에 전액을 요구한다면 무엇에 대한 비용인지, 누가 받는지, 취소되면 어떻게 되는지 물으세요.</p>')
body.append('<h3 style="font-size:1.1rem;margin:22px 0 4px">싼 투어는 나쁜 투어인가요?</h3>')
body.append('<p>무조건 그렇지는 않습니다. 가격을 낮추기 위해 줄이는 것은 차에 타는 인원, 음식, 공원에서 보내는 시간입니다. 이 세 가지를 물으면 그 견적이 무엇인지 스스로 말합니다.</p>')
body.append('<h3 style="font-size:1.1rem;margin:22px 0 4px">투어 없이 혼자 캠핑할 수 있나요?</h3>')
body.append('<p>아니요. 공원은 가이드, 허가, 등록 차량을 요구합니다. 선택할 수 있는 것은 누가 당신을 데려가느냐입니다.</p>')
body.append('</div>')

body.append(our_pick_ko('회사 인보이스, 카드 결제, 서른 명 단체가 필요하다면 카이로의 정식 여행사가 맞는 선택입니다.',
                        heading='다섯 질문에 답을 들었다면 저희 추천: 하얀 사막 투어'))

body.append('<div class="wrap"><div class="cta"><h2>다섯 질문을 저희에게 해 보세요</h2>\n'
    '<p style="color:#d8cfc4">왓츠앱으로 문의하시면 결정 전에 서면으로 답해 드립니다. 미리 지불하는 금액은 없습니다.</p>\n'
    '<a data-placement="in-text" class="btn" href="' + WA + '" rel="noopener">왓츠앱으로 문의</a>'
    '<a class="btn btn2" href="/ko/hayan-sagmak-safari-2il/">전체 일정 보기</a></div></div>')

body.append('<div class="wrap"><h2>다른 가이드</h2>')
body.append(cards([
    ('/ko/guides/hayan-sagmak-tueo-yeyag/', '/img/black-desert-camp.webp', '검은 사막의 어두운 언덕 아래 베두인 캠프와 4x4', 1080, 810,
     '투어 예약 안내', '예약이 어떻게 진행되고 무엇이 미리 정해지는지.'),
    ('/ko/guides/hayan-sagmak-okineun-siwa/', '/img/chalk-sunset-wide-1200.webp', '해질녘 하얀 사막의 백악 지형', 1200, 920,
     '하얀 사막 또는 시와?', '이틀 대 나흘, 그리고 시와가 나은 경우.'),
    ('/ko/guides/hayan-sagmak-okineun-payum/', '/img/mushroom-chicken-golden-wide.webp', '황금빛 저녁의 하얀 사막 백악 지형', 1080, 810,
     '하얀 사막 또는 파이윰?', '파이윰은 하루, 하얀 사막은 하룻밤이 필요합니다.'),
]))
body.append('</div>')

body.append('<div class="wrap">')
body.append('<aside class="cite-us" style="margin-top:36px;background:#fffdf9;border:1px solid #e5dccf;border-radius:14px;padding:18px 20px">\n'
    '<h2 style="font-size:1.05rem;margin:0 0 8px">이 가이드 인용하기</h2>\n'
    '<p style="font-size:.9rem;color:#5a5044;margin:0 0 10px">하얀 사막에 대해 쓰시나요? 원문 링크와 함께 이 가이드를 인용하셔도 됩니다:</p>\n'
    '<textarea readonly onclick="this.select()" style="width:100%;font:12px/1.5 monospace;padding:10px;border:1px solid #e5dccf;border-radius:8px;background:#f7f1e7" rows="2">'
    '&lt;a href=&quot;' + URL + '&quot;&gt;하얀 사막 투어 업체를 고르는 법 - Explore White Desert&lt;/a&gt;</textarea>\n</aside>')
body.append('<div class="ewd-plan" style="max-width:760px;margin:26px auto;padding:16px 20px;background:#fff;'
    'border:1px solid rgba(43,28,16,.12);border-radius:14px"><b>여행 계획:</b> '
    '<a href="/ko/hayan-sagmak-safari-2il/">카이로 출발 하얀 사막 1박 2일</a> &middot; '
    '<a href="/ko/guides/hayan-sagmak-tueo-yeyag/">투어 예약 안내</a> &middot; '
    '<a href="/ko/faq/">FAQ</a></div>')
body.append('<div class="ewd-wacta" style="max-width:760px;margin:26px auto;padding:18px 20px;background:#fff;'
    'border:1px solid rgba(43,28,16,.12);border-radius:14px;text-align:center">'
    '<p style="margin:0 0 10px;font-weight:700">하얀 사막으로 떠날 준비가 되셨나요? 왓츠앱으로 문의하세요.</p>'
    '<a data-placement="in-text" href="' + WA + '" rel="noopener" style="display:inline-block;background:#1faa55;'
    'color:#fff;text-decoration:none;padding:12px 26px;border-radius:999px;font-weight:700">왓츠앱으로 예약</a></div>')
body.append('</div>')

cfg = {
    'url': URL,
    'title': '하얀 사막 투어 업체 선택법 (그리고 나쁜 업체 구별법)',
    'desc': '바하리야 현지 팀과 카이로 중개업자를 가르는 다섯 가지 질문, 피해야 할 신호, 그리고 저희가 그 다섯에 답하는 방식.',
    'og_image': 'https://explorewhitedesert.com/img/guests-landcruiser.webp',
    'ld_headline': '하얀 사막 투어 업체를 고르는 법, 그리고 나쁜 업체를 알아보는 법',
    'ld_desc': '현지 팀과 중개업자를 구별하는 다섯 가지 질문, 경계해야 할 신호, 그리고 저희가 스스로 답하는 방식.',
    'hreflang': [('ko', URL), ('en', EN), ('en-US', EN), ('en-GB', EN), ('en-AU', EN), ('x-default', EN)],
    'faq': [
        ('믿을 만한 투어인지 어떻게 알 수 있나요?', '다섯 질문으로 알 수 있습니다. 진짜 업체는 누가 운전하는지, 허가가 누구 이름인지, 캠프에 무엇이 있는지, 어떤 차량인지, 언제 지불하는지를 구체적으로 답합니다. 다섯 중 하나라도 흐리면 그것이 답입니다.'),
        ('미리 지불해야 하나요?', '바하리야에서는 여행 후 지불이 관례입니다. 몇 주 전에 전액을 요구한다면 무엇에 대한 비용인지, 누가 받는지, 취소되면 어떻게 되는지 물으세요.'),
        ('싼 투어는 나쁜 투어인가요?', '무조건 그렇지는 않습니다. 가격을 낮추기 위해 줄이는 것은 차에 타는 인원, 음식, 공원에서 보내는 시간입니다. 이 세 가지를 물으면 그 견적이 무엇인지 스스로 말합니다.'),
        ('투어 없이 혼자 캠핑할 수 있나요?', '아니요. 공원은 가이드, 허가, 등록 차량을 요구합니다. 선택할 수 있는 것은 누가 당신을 데려가느냐입니다.'),
    ],
    'body': '\n'.join(body),
    'cite': '',
}
json.dump(cfg, open('/tmp/ko3.json', 'w', encoding='utf-8'), ensure_ascii=False)
print('ok', len(cfg['body']))
