import requests
import json

url = "https://www.midasbuy.com/midas/usc/v1/123123/emaillogin"

payload = {
  "encrypt_msg": "Blx7+UxSQW+Qna4eS3nUj5V0odfSivSj4fchzpP4CzudnmXwLnh/hn4BCLiyGfRThcNyJRX/mh/idarHZjThmGURIgJGYJh4X+h7oivwjolqjtdthmZNNxjvls4nRBDhFY1Iq93inuSkJEa+MFoLW4QMhA17rhfvaQqJPPNZRfE0HK3ONc8XljZDE9q6GVHLAFeG2leZlB5IWwl/epUa7VvlDRFjV4k7CjbQhFNUjPgTrEAMHGIBkchHFRS4ZZzDcSTE2YajCfwwf2+59GnKnY8qJMbHCosNSTCVVEz5wjvcJYUOQ2Rp8gtp+72fyBoaUQXwo9z0ascAHhXwVVnEOCzLuqmYy0qC5twWsbwtHjtjXZAIz/vT5rLD/deK5PFxUAVLqZ8MCAx4UMIBSS5IYAQKlW456KRWjEAaFAZ66gYoqJ456p2+SKM5tMP1jH7ogBw6s9R9WIv1XKmH1qqpnRIlJkzHueJnLxY827N/CsPfLEpblcfrypNjvRYM3perVt5VRn4FBhSVo7fxj8fF+XENcjFAR6FRfhDQyau+KMwIcy2C8m50DNgUKiupAEL3riAq0hiqiKEV/teeXcXi91WlIdBiofiknshlElrm23udvwp1BETPkD20OQj1SYs6SkyIDrw75sQacGXyaJdDTmpr5Pm1rSx7L5bf0ncsc5t17wOR0zp6BIcoJhGU3lwTniIiIlBzFLpXFT59zRA4/depLbTz6EoJ/SzBDo2EwjxqkjNc04iH1JjGzfwWv5Q9Af87TqPc6uonQDhjK0a89UeBL21T5J+riA18e9Bxg7Xm3ETaaqLM2mwUDic2VF4kVM5BTjg7M4xbKvbY1quup5mjSAGLpYXFj/2IrwktmchiwvlL+EzYGoe5uda7nk8pIXPGzMGDVWsCMA/eAN4GQsuR+7w1zCHWxdyBXf85q3pX5WJR7fvoqmyxtKqP9uAxIq1/fuHDLNeM3HBapNiL4CWKvTrAEoJVsskfRs5wsM8+YKa5TA3qssQ7M5cCv/imhe/uNEKtG32O9+jhjxy5FPjpQhhBOEQ9soGwH5G2pJGtnxGVJs9H/8h9N5hX6sziOPVmiJeTT7C4LKYpGbQ/BA==",
  "ctoken_ver": "1.0.1",
  "ctoken": "9de1a6d23d56695ea218e178e258c58b711cf50f41fbc18a63b5f05450b4ccc6d66b4c2ab44a40c9bdf3903fe468b50b"
}

headers = {
  'User-Agent': "Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Mobile Safari/537.36",
  'Accept': "application/json, text/plain, */*",
  'sec-ch-ua': "\"Chromium\";v=\"139\", \"Not;A=Brand\";v=\"99\"",
  'csrftokentime': "1778185943",
  'csrftokenv2': "b9f2df6009de40893aa7709a1e6d9b4fc5b17e6132fd715ce5e7aaf227f791ae",
  'versions': "v0.0.0-init",
  'sec-ch-ua-mobile': "?1",
  'traceparent': "00-c7fcf632546b5d590f169f00f441d54c-342f497d2b9d5910-01",
  'content-type': "application/json;charset=UTF-8",
  'sec-ch-ua-platform': "\"Android\"",
  'origin': "https://www.midasbuy.com",
  'sec-fetch-site': "same-origin",
  'sec-fetch-mode': "cors",
  'sec-fetch-dest': "empty",
  'referer': "https://www.midasbuy.com/midasbuy/eg/login",
  'accept-language': "ar-IQ,ar;q=0.9,en-US;q=0.8,en;q=0.7",
  'Cookie': "midasbuyDeviceId=0192403722801914421778185653547; country=iq; tencent_tdrc=SChn7H3BPXVRLMM4VdbRt4xUBPMR5bhLzE; forterToken=7ed20eee820c4f21963ffbfb7b61807f_1778185660366__UDF43-m4_27ck_; select_cookie=1; _gid=GA1.2.754293282.1778185674; _gcl_au=1.1.512577956.1778185676; UUID=07637703273503598177818584259790294; shopcode=midasbuy; select_country=eg; _gat_UA-21773189-2=1; _ga=GA1.1.1698111804.1778185674; cookie_control=1|1; _ga_NQX2JD8STG=GS2.1.s1778185675$o1$g1$t1778185940$j60$l0$h0"
}

response = requests.post(url, data=json.dumps(payload), headers=headers)

print(response.text)
