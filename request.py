from curl_cffi import requests as re
import random

session = re.Session()

user_agent=[
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Ubuntu Chromium/37.0.2062.94 Chrome/37.0.2062.94 Safari/537.36",
    "Mozilla/5.0 (Windows NT 6.1; WOW64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/45.0.2454.85 Safari/537.36",
    "Mozilla/5.0 (Windows NT 6.1; WOW64; Trident/7.0; rv:11.0) like Gecko",
    "Mozilla/5.0 (Windows NT 6.1; WOW64; rv:40.0) Gecko/20100101 Firefox/40.0",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_10_5) AppleWebKit/600.8.9 (KHTML, like Gecko) Version/8.0.8 Safari/600.8.9",
    "Mozilla/5.0 (iPad; CPU OS 8_4_1 like Mac OS X) AppleWebKit/600.1.4 (KHTML, like Gecko) Version/8.0 Mobile/12H321 Safari/600.1.4",
    "Mozilla/5.0 (Windows NT 6.3; WOW64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/45.0.2454.85 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; WOW64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/45.0.2454.85 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/42.0.2311.135 Safari/537.36 Edge/12.10240",
    "Mozilla/5.0 (Windows NT 6.3; WOW64; rv:40.0) Gecko/20100101 Firefox/40.0",
    "Mozilla/5.0 (Windows NT 6.3; WOW64; Trident/7.0; rv:11.0) like Gecko",
    "Mozilla/5.0 (Windows NT 6.1) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/45.0.2454.85 Safari/537.36",
    "Mozilla/5.0 (Windows NT 6.1; Trident/7.0; rv:11.0) like Gecko",
    "Mozilla/5.0 (Windows NT 10.0; WOW64; rv:40.0) Gecko/20100101 Firefox/40.0",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_10_4) AppleWebKit/600.7.12 (KHTML, like Gecko) Version/8.0.7 Safari/600.7.12",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_10_5) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/45.0.2454.85 Safari/537.36",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10.10; rv:40.0) Gecko/20100101 Firefox/40.0",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_9_5) AppleWebKit/600.8.9 (KHTML, like Gecko) Version/7.1.8 Safari/537.85.17",
    "Mozilla/5.0 (iPad; CPU OS 8_4 like Mac OS X) AppleWebKit/600.1.4 (KHTML, like Gecko) Version/8.0 Mobile/12H143 Safari/600.1.4",
    "Mozilla/5.0 (iPad; CPU OS 8_3 like Mac OS X) AppleWebKit/600.1.4 (KHTML, like Gecko) Version/8.0 Mobile/12F69 Safari/600.1.4"
]
def request(url):
    cookies = {
        'eCookieId': '632728b1-bcc7-4a28-82e9-50ca4769da70',
        'REQUEST_ID': 'VFYHckDy57pMjWq3VS8wH',
        'mt.v': '5.799367260.1778825082925',
        'preferedstore': '6997',
        'GCVE': 'false',
        'akacd_default': '2147483647~rv=37~id=4508ec21a1449c704aa4fc290ec42f43',
        's_ecid': 'MCMID%7C01390927441255267882871145911925003840',
        '_gcl_au': '1.1.1985731531.1778825089',
        '_ga': 'GA1.1.883897604.1778825089',
        '_scid': 'BbahXMSinNCgphKmzKvepcjLbdL7HK3n',
        '_y2': '1%3AeyJjIjp7fX0%3D%3AMTc0OTg2MjMwNA%3D%3D%3A99',
        'thrive_fp_uuid': 'AAAAAZ4qPNBhiuVC47Mfi3y0ty_2k1uNBJMAQaApYvgzFvVkt8VTthLu',
        '_fbp': 'fb.1.1778825089426.345940162455173633',
        '_sctr': '1%7C1778783400000',
        'QuantumMetricUserID': '4278572253fe4210e31e4c972633e24b',
        's_tbe': '1778825245601',
        'BVBRANDID': '423f8870-c35b-41f9-b75b-a407f3361162',
        'OptanonConsent': 'isGpcEnabled=0&datestamp=Fri+May+15+2026+13%3A08%3A04+GMT%2B0530+(India+Standard+Time)&version=202510.2.0&browserGpcFlag=0&isIABGlobal=false&hosts=&consentId=8c200c33-7291-4c3f-901e-ec33018459c6&interactionCount=1&isAnonUser=1&landingPath=NotLandingPage&groups=C0001%3A1%2CC0003%3A1%2CC0004%3A1%2CC0002%3A1&AwaitingReconsent=false&geolocation=IN%3BGJ',
        'OptanonAlertBoxClosed': '2026-05-15T07:38:04.910Z',
        'RT': '"z=1&dm=www.autozone.com&si=2f4e830b-4f91-484e-aa82-6219a2ec9b65&ss=mp6k1nmr&sl=0&tt=0&nu=rv1yaan&cl=3in13"',
        '_yi': '1%3AeyJsaSI6bnVsbCwic2UiOnsiYyI6MSwiZWMiOjU3LCJsYSI6MTc3ODgzNTMzNjY1NiwicCI6Nywic2MiOjk5NjR9LCJ1Ijp7ImlkIjoiZDE4NmIxNzctOGQ1MC00ZWIwLWEzYjAtN2FlNjExY2E3ZmQ2IiwiZmwiOiIwIn19%3ALTE0MzE4NDYxMTI%3D%3A99',
        'AMCVS_0E3334FA53DA8C980A490D44%40AdobeOrg': '1',
        'AMCV_0E3334FA53DA8C980A490D44%40AdobeOrg': '1406116232%7CMCIDTS%7C20589%7CMCMID%7C01390927441255267882871145911925003840%7CMCAAMLH-1779442545%7C12%7CMCAAMB-1779442545%7C6G1ynYcLPuiQxYZrsz_pkqfLG9yMXBpb2zX5dvJdYQJzPXImdj0y%7CMCOPTOUT-1778844945s%7CNONE%7CMCAID%7CNONE%7CvVersion%7C2.5.0',
        's_pn': 'az%3Abot_management%3Acaptcha',
        'sc_lv_s': 'Less%20than%201%20day',
        's_vnum': '1780252200243%26vn%3D3',
        's_invisit': 'true',
        's_cc': 'true',
        's_ppvl': '%5B%5BB%5D%5D',
        'sc_nrv': '1778837809153-Repeat',
        'sc_lv': '1778837809153',
        's_p24': 'https%3A%2F%2Fwww.autozone.com%2Fsitemap_index.xml',
        'utag_main': 'v_id:019e2a3cc975001b0e412279102f0506f0019067007f0$_sn:4$_se:2$_ss:0$_st:1778839607169$vapi_domain:autozone.com$dc_visit:4$ses_id:1778837743667%3Bexp-session$_pn:2%3Bexp-session$dc_event:2%3Bexp-session$dc_region:ap-east-1%3Bexp-session',
        '_scid_r': 'FjahXMSinNCgphKmzKvepcjLbdL7HK3nh5Pr7A',
        'QSI_HistorySession': 'https%3A%2F%2Fwww.autozone.com%2F~1778837745859%7Chttps%3A%2F%2Fwww.autozone.com%2Fsitemap_index.xml~1778837809605',
        's_ppv': 'az%253Abot_management%253Acaptcha%2C100%2C99%2C584%2C1283%2C584%2C1280%2C720%2C1.5%2CP',
        'datadome': '2jLyivy~ynyM5OgBEYHsjS2qhIy8qno7DEv1eq7Wsjdcu1iYSKKuVFNjwERxTmNYARbm6DW4IBCi7ZoqRrA1a1WhT5YfOrF856JK7AXZml_zmbPhrU4b3P2SaPDQkNIE',
        '_pxdc': 'Human',
        'datadome_analytics_botName': '',
        '_ga_GEFNYC68GY': 'GS2.1.s1778837745$o4$g1$t1778837836$j33$l0$h645982990',
    }

    headers = {
        'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
        'accept-language': 'en-US,en;q=0.9',
        # 'cache-control': 'max-age=0',
        'if-modified-since': 'Fri, 15 May 2026 06:52:12 GMT',
        'if-none-match': '"c0c4f0b54b26f9a0c3ce0c71591d8f2a:1778827933.264691"',
        'priority': 'u=0, i',
        'referer': 'https://www.autozone.com/sitemap_index.xml',
        'sec-ch-device-memory': '16',
        'sec-ch-ua': '"Chromium";v="148", "Google Chrome";v="148", "Not/A)Brand";v="99"',
        'sec-ch-ua-arch': '"x86"',
        'sec-ch-ua-full-version-list': '"Chromium";v="148.0.7778.168", "Google Chrome";v="148.0.7778.168", "Not/A)Brand";v="99.0.0.0"',
        'sec-ch-ua-mobile': '?0',
        'sec-ch-ua-model': '""',
        'sec-ch-ua-platform': '"Windows"',
        'sec-fetch-dest': 'document',
        'sec-fetch-mode': 'navigate',
        'sec-fetch-site': 'same-origin',
        'sec-fetch-user': '?1',
        'upgrade-insecure-requests': '1',
        'user-agent': random.choice(user_agent),
        # 'cookie': 'eCookieId=632728b1-bcc7-4a28-82e9-50ca4769da70; REQUEST_ID=VFYHckDy57pMjWq3VS8wH; mt.v=5.799367260.1778825082925; preferedstore=6997; GCVE=false; akacd_default=2147483647~rv=37~id=4508ec21a1449c704aa4fc290ec42f43; s_ecid=MCMID%7C01390927441255267882871145911925003840; _gcl_au=1.1.1985731531.1778825089; _ga=GA1.1.883897604.1778825089; _scid=BbahXMSinNCgphKmzKvepcjLbdL7HK3n; _y2=1%3AeyJjIjp7fX0%3D%3AMTc0OTg2MjMwNA%3D%3D%3A99; thrive_fp_uuid=AAAAAZ4qPNBhiuVC47Mfi3y0ty_2k1uNBJMAQaApYvgzFvVkt8VTthLu; _fbp=fb.1.1778825089426.345940162455173633; _sctr=1%7C1778783400000; QuantumMetricUserID=4278572253fe4210e31e4c972633e24b; s_tbe=1778825245601; BVBRANDID=423f8870-c35b-41f9-b75b-a407f3361162; OptanonConsent=isGpcEnabled=0&datestamp=Fri+May+15+2026+13%3A08%3A04+GMT%2B0530+(India+Standard+Time)&version=202510.2.0&browserGpcFlag=0&isIABGlobal=false&hosts=&consentId=8c200c33-7291-4c3f-901e-ec33018459c6&interactionCount=1&isAnonUser=1&landingPath=NotLandingPage&groups=C0001%3A1%2CC0003%3A1%2CC0004%3A1%2CC0002%3A1&AwaitingReconsent=false&geolocation=IN%3BGJ; OptanonAlertBoxClosed=2026-05-15T07:38:04.910Z; RT="z=1&dm=www.autozone.com&si=2f4e830b-4f91-484e-aa82-6219a2ec9b65&ss=mp6k1nmr&sl=0&tt=0&nu=rv1yaan&cl=3in13"; _yi=1%3AeyJsaSI6bnVsbCwic2UiOnsiYyI6MSwiZWMiOjU3LCJsYSI6MTc3ODgzNTMzNjY1NiwicCI6Nywic2MiOjk5NjR9LCJ1Ijp7ImlkIjoiZDE4NmIxNzctOGQ1MC00ZWIwLWEzYjAtN2FlNjExY2E3ZmQ2IiwiZmwiOiIwIn19%3ALTE0MzE4NDYxMTI%3D%3A99; AMCVS_0E3334FA53DA8C980A490D44%40AdobeOrg=1; AMCV_0E3334FA53DA8C980A490D44%40AdobeOrg=1406116232%7CMCIDTS%7C20589%7CMCMID%7C01390927441255267882871145911925003840%7CMCAAMLH-1779442545%7C12%7CMCAAMB-1779442545%7C6G1ynYcLPuiQxYZrsz_pkqfLG9yMXBpb2zX5dvJdYQJzPXImdj0y%7CMCOPTOUT-1778844945s%7CNONE%7CMCAID%7CNONE%7CvVersion%7C2.5.0; s_pn=az%3Abot_management%3Acaptcha; sc_lv_s=Less%20than%201%20day; s_vnum=1780252200243%26vn%3D3; s_invisit=true; s_cc=true; s_ppvl=%5B%5BB%5D%5D; sc_nrv=1778837809153-Repeat; sc_lv=1778837809153; s_p24=https%3A%2F%2Fwww.autozone.com%2Fsitemap_index.xml; utag_main=v_id:019e2a3cc975001b0e412279102f0506f0019067007f0$_sn:4$_se:2$_ss:0$_st:1778839607169$vapi_domain:autozone.com$dc_visit:4$ses_id:1778837743667%3Bexp-session$_pn:2%3Bexp-session$dc_event:2%3Bexp-session$dc_region:ap-east-1%3Bexp-session; _scid_r=FjahXMSinNCgphKmzKvepcjLbdL7HK3nh5Pr7A; QSI_HistorySession=https%3A%2F%2Fwww.autozone.com%2F~1778837745859%7Chttps%3A%2F%2Fwww.autozone.com%2Fsitemap_index.xml~1778837809605; s_ppv=az%253Abot_management%253Acaptcha%2C100%2C99%2C584%2C1283%2C584%2C1280%2C720%2C1.5%2CP; datadome=3Nd78ng1nTGtikXTfzP_OsmWSjhck7hkdrhuHE2z1jBxYZWLiURJZF2FWVRvgG60KcZZwQDbkX1Eg3qyaZM7yVeTrvtEcW5N94Dfy6O_7okTKuQ_s_jV9hAiNWmjy84N; _pxdc=Human; datadome_analytics_botName=; _ga_GEFNYC68GY=GS2.1.s1778837745$o4$g1$t1778837836$j33$l0$h645982990',
    }


    responce=session.get(url,cookies=cookies,headers=headers)
    print(responce.status_code)
    try:
        if responce.status_code==200:
            return responce.text 
    except Exception as e:
        print("Error",e)


def request_gzip(url):
    cookies = {
        'eCookieId': '632728b1-bcc7-4a28-82e9-50ca4769da70',
        'REQUEST_ID': 'VFYHckDy57pMjWq3VS8wH',
        'mt.v': '5.799367260.1778825082925',
        'preferedstore': '6997',
        'GCVE': 'false',
        'akacd_default': '2147483647~rv=37~id=4508ec21a1449c704aa4fc290ec42f43',
        's_ecid': 'MCMID%7C01390927441255267882871145911925003840',
        '_gcl_au': '1.1.1985731531.1778825089',
        '_ga': 'GA1.1.883897604.1778825089',
        '_scid': 'BbahXMSinNCgphKmzKvepcjLbdL7HK3n',
        '_y2': '1%3AeyJjIjp7fX0%3D%3AMTc0OTg2MjMwNA%3D%3D%3A99',
        'thrive_fp_uuid': 'AAAAAZ4qPNBhiuVC47Mfi3y0ty_2k1uNBJMAQaApYvgzFvVkt8VTthLu',
        '_fbp': 'fb.1.1778825089426.345940162455173633',
        '_sctr': '1%7C1778783400000',
        'QuantumMetricUserID': '4278572253fe4210e31e4c972633e24b',
        's_tbe': '1778825245601',
        'BVBRANDID': '423f8870-c35b-41f9-b75b-a407f3361162',
        'OptanonConsent': 'isGpcEnabled=0&datestamp=Fri+May+15+2026+13%3A08%3A04+GMT%2B0530+(India+Standard+Time)&version=202510.2.0&browserGpcFlag=0&isIABGlobal=false&hosts=&consentId=8c200c33-7291-4c3f-901e-ec33018459c6&interactionCount=1&isAnonUser=1&landingPath=NotLandingPage&groups=C0001%3A1%2CC0003%3A1%2CC0004%3A1%2CC0002%3A1&AwaitingReconsent=false&geolocation=IN%3BGJ',
        'OptanonAlertBoxClosed': '2026-05-15T07:38:04.910Z',
        'RT': '"z=1&dm=www.autozone.com&si=2f4e830b-4f91-484e-aa82-6219a2ec9b65&ss=mp6k1nmr&sl=0&tt=0&nu=rv1yaan&cl=3in13"',
        '_yi': '1%3AeyJsaSI6bnVsbCwic2UiOnsiYyI6MSwiZWMiOjU3LCJsYSI6MTc3ODgzNTMzNjY1NiwicCI6Nywic2MiOjk5NjR9LCJ1Ijp7ImlkIjoiZDE4NmIxNzctOGQ1MC00ZWIwLWEzYjAtN2FlNjExY2E3ZmQ2IiwiZmwiOiIwIn19%3ALTE0MzE4NDYxMTI%3D%3A99',
        'AMCVS_0E3334FA53DA8C980A490D44%40AdobeOrg': '1',
        'AMCV_0E3334FA53DA8C980A490D44%40AdobeOrg': '1406116232%7CMCIDTS%7C20589%7CMCMID%7C01390927441255267882871145911925003840%7CMCAAMLH-1779442545%7C12%7CMCAAMB-1779442545%7C6G1ynYcLPuiQxYZrsz_pkqfLG9yMXBpb2zX5dvJdYQJzPXImdj0y%7CMCOPTOUT-1778844945s%7CNONE%7CMCAID%7CNONE%7CvVersion%7C2.5.0',
        's_pn': 'az%3Abot_management%3Acaptcha',
        'sc_lv_s': 'Less%20than%201%20day',
        's_vnum': '1780252200243%26vn%3D3',
        's_invisit': 'true',
        's_cc': 'true',
        's_ppvl': '%5B%5BB%5D%5D',
        'sc_nrv': '1778837809153-Repeat',
        'sc_lv': '1778837809153',
        's_p24': 'https%3A%2F%2Fwww.autozone.com%2Fsitemap_index.xml',
        'utag_main': 'v_id:019e2a3cc975001b0e412279102f0506f0019067007f0$_sn:4$_se:2$_ss:0$_st:1778839607169$vapi_domain:autozone.com$dc_visit:4$ses_id:1778837743667%3Bexp-session$_pn:2%3Bexp-session$dc_event:2%3Bexp-session$dc_region:ap-east-1%3Bexp-session',
        '_scid_r': 'FjahXMSinNCgphKmzKvepcjLbdL7HK3nh5Pr7A',
        'QSI_HistorySession': 'https%3A%2F%2Fwww.autozone.com%2F~1778837745859%7Chttps%3A%2F%2Fwww.autozone.com%2Fsitemap_index.xml~1778837809605',
        's_ppv': 'az%253Abot_management%253Acaptcha%2C100%2C99%2C584%2C1283%2C584%2C1280%2C720%2C1.5%2CP',
        'datadome': 'AS_h~bWtsQ5Nt2fN_TouWyClNz7Ma8t56qM~UKOICcijbbPX_iHUBXTrJglnDrWK5eqPMppZW7KTUr1Gl_oLBE2WOJoq2c77jb3Zo1KIp_P47G1~Qgqj5~pmlKLViCrX',
        '_pxdc': 'Human',
        'datadome_analytics_botName': '',
        '_ga_GEFNYC68GY': 'GS2.1.s1778837745$o4$g1$t1778837836$j33$l0$h645982990',
    }

    headers = {
        'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
        'accept-language': 'en-US,en;q=0.9',
        # 'cache-control': 'max-age=0',
        'if-modified-since': 'Fri, 15 May 2026 06:52:12 GMT',
        'if-none-match': '"c0c4f0b54b26f9a0c3ce0c71591d8f2a:1778827933.264691"',
        'priority': 'u=0, i',
        'referer': 'https://www.autozone.com/sitemap_index.xml',
        'sec-ch-device-memory': '16',
        'sec-ch-ua': '"Chromium";v="148", "Google Chrome";v="148", "Not/A)Brand";v="99"',
        'sec-ch-ua-arch': '"x86"',
        'sec-ch-ua-full-version-list': '"Chromium";v="148.0.7778.168", "Google Chrome";v="148.0.7778.168", "Not/A)Brand";v="99.0.0.0"',
        'sec-ch-ua-mobile': '?0',
        'sec-ch-ua-model': '""',
        'sec-ch-ua-platform': '"Windows"',
        'sec-fetch-dest': 'document',
        'sec-fetch-mode': 'navigate',
        'sec-fetch-site': 'same-origin',
        'sec-fetch-user': '?1',
        'upgrade-insecure-requests': '1',
        'user-agent': random.choice(user_agent),
        # 'cookie': 'eCookieId=632728b1-bcc7-4a28-82e9-50ca4769da70; REQUEST_ID=VFYHckDy57pMjWq3VS8wH; mt.v=5.799367260.1778825082925; preferedstore=6997; GCVE=false; akacd_default=2147483647~rv=37~id=4508ec21a1449c704aa4fc290ec42f43; s_ecid=MCMID%7C01390927441255267882871145911925003840; _gcl_au=1.1.1985731531.1778825089; _ga=GA1.1.883897604.1778825089; _scid=BbahXMSinNCgphKmzKvepcjLbdL7HK3n; _y2=1%3AeyJjIjp7fX0%3D%3AMTc0OTg2MjMwNA%3D%3D%3A99; thrive_fp_uuid=AAAAAZ4qPNBhiuVC47Mfi3y0ty_2k1uNBJMAQaApYvgzFvVkt8VTthLu; _fbp=fb.1.1778825089426.345940162455173633; _sctr=1%7C1778783400000; QuantumMetricUserID=4278572253fe4210e31e4c972633e24b; s_tbe=1778825245601; BVBRANDID=423f8870-c35b-41f9-b75b-a407f3361162; OptanonConsent=isGpcEnabled=0&datestamp=Fri+May+15+2026+13%3A08%3A04+GMT%2B0530+(India+Standard+Time)&version=202510.2.0&browserGpcFlag=0&isIABGlobal=false&hosts=&consentId=8c200c33-7291-4c3f-901e-ec33018459c6&interactionCount=1&isAnonUser=1&landingPath=NotLandingPage&groups=C0001%3A1%2CC0003%3A1%2CC0004%3A1%2CC0002%3A1&AwaitingReconsent=false&geolocation=IN%3BGJ; OptanonAlertBoxClosed=2026-05-15T07:38:04.910Z; RT="z=1&dm=www.autozone.com&si=2f4e830b-4f91-484e-aa82-6219a2ec9b65&ss=mp6k1nmr&sl=0&tt=0&nu=rv1yaan&cl=3in13"; _yi=1%3AeyJsaSI6bnVsbCwic2UiOnsiYyI6MSwiZWMiOjU3LCJsYSI6MTc3ODgzNTMzNjY1NiwicCI6Nywic2MiOjk5NjR9LCJ1Ijp7ImlkIjoiZDE4NmIxNzctOGQ1MC00ZWIwLWEzYjAtN2FlNjExY2E3ZmQ2IiwiZmwiOiIwIn19%3ALTE0MzE4NDYxMTI%3D%3A99; AMCVS_0E3334FA53DA8C980A490D44%40AdobeOrg=1; AMCV_0E3334FA53DA8C980A490D44%40AdobeOrg=1406116232%7CMCIDTS%7C20589%7CMCMID%7C01390927441255267882871145911925003840%7CMCAAMLH-1779442545%7C12%7CMCAAMB-1779442545%7C6G1ynYcLPuiQxYZrsz_pkqfLG9yMXBpb2zX5dvJdYQJzPXImdj0y%7CMCOPTOUT-1778844945s%7CNONE%7CMCAID%7CNONE%7CvVersion%7C2.5.0; s_pn=az%3Abot_management%3Acaptcha; sc_lv_s=Less%20than%201%20day; s_vnum=1780252200243%26vn%3D3; s_invisit=true; s_cc=true; s_ppvl=%5B%5BB%5D%5D; sc_nrv=1778837809153-Repeat; sc_lv=1778837809153; s_p24=https%3A%2F%2Fwww.autozone.com%2Fsitemap_index.xml; utag_main=v_id:019e2a3cc975001b0e412279102f0506f0019067007f0$_sn:4$_se:2$_ss:0$_st:1778839607169$vapi_domain:autozone.com$dc_visit:4$ses_id:1778837743667%3Bexp-session$_pn:2%3Bexp-session$dc_event:2%3Bexp-session$dc_region:ap-east-1%3Bexp-session; _scid_r=FjahXMSinNCgphKmzKvepcjLbdL7HK3nh5Pr7A; QSI_HistorySession=https%3A%2F%2Fwww.autozone.com%2F~1778837745859%7Chttps%3A%2F%2Fwww.autozone.com%2Fsitemap_index.xml~1778837809605; s_ppv=az%253Abot_management%253Acaptcha%2C100%2C99%2C584%2C1283%2C584%2C1280%2C720%2C1.5%2CP; datadome=3Nd78ng1nTGtikXTfzP_OsmWSjhck7hkdrhuHE2z1jBxYZWLiURJZF2FWVRvgG60KcZZwQDbkX1Eg3qyaZM7yVeTrvtEcW5N94Dfy6O_7okTKuQ_s_jV9hAiNWmjy84N; _pxdc=Human; datadome_analytics_botName=; _ga_GEFNYC68GY=GS2.1.s1778837745$o4$g1$t1778837836$j33$l0$h645982990',
    }


    responce=re.get(url,cookies=cookies,headers=headers)
    try:
        if responce.status_code==200:
            return responce.content 
    except Exception as e:
        print("Error",e)
