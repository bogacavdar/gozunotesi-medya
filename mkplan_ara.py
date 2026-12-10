import json,shutil,os,sys
DD=sys.argv[1]
GUNLER={'01':('1 Aralık Salı','1 ARALIK SALI','1 aralık'),'02':('2 Aralık Çarşamba','2 ARALIK ÇARŞAMBA','2 aralık'),'03':('3 Aralık Perşembe','3 ARALIK PERŞEMBE','3 aralık'),'04':('4 Aralık Cuma','4 ARALIK CUMA','4 aralık'),'05':('5 Aralık Cumartesi','5 ARALIK CUMARTESİ','5 aralık'),'06':('6 Aralık Pazar','6 ARALIK PAZAR','6 aralık'),'07':('7 Aralık Pazartesi','7 ARALIK PAZARTESİ','7 aralık'),'08':('8 Aralık Salı','8 ARALIK SALI','8 aralık'),'09':('9 Aralık Çarşamba','9 ARALIK ÇARŞAMBA','9 aralık'),'10':('10 Aralık Perşembe','10 ARALIK PERŞEMBE','10 aralık'),'11':('11 Aralık Cuma','11 ARALIK CUMA','11 aralık'),'12':('12 Aralık Cumartesi','12 ARALIK CUMARTESİ','12 aralık')}
EKS={'01':[('15:00','13_gokyuzu_son_dordun','son_dordun'),('18:00','14_uyum_akrep_oglak','akrep_oglak'),('20:00','15_tarot_ermis','tarot_ermis')],'02':[('15:00','13_astral_rehber_ruh','astral_3'),('18:00','14_uyum_ikizler_kova','ikizler_kova'),('20:00','15_ruya_eski_sevgili','ruyada_eski_sevgili')],'03':[('15:00','13_siralama_aralik_surpriz','aralik_surpriz'),('18:00','14_uyum_balik_boga','balik_boga'),('20:00','15_element_su_burclari','su_burclari')],'04':[('15:00','13_gokyuzu_venus_akrep','venus_akrep'),('18:00','14_uyum_basak_akrep','basak_akrep'),('20:00','15_tarot_adalet','tarot_adalet')],'05':[('11:00','13_kahve_fali','kahve_fali'),('15:00','14_gokyuzu_ay_venus_akrep','ay_venus_akrep'),('18:00','15_uyum_aslan_yay','aslan_yay')],'06':[('12:00','13_element_ates_burclari','ates_burclari'),('15:00','14_gokyuzu_merkur_yay','merkur_yay'),('18:00','15_uyum_koc_yengec','koc_yengec')],'07':[('12:00','13_genel_burc_mutfak','burc_mutfak'),('15:00','14_ruya_ruyada_su','ruyada_su'),('18:00','15_uyum_akrep_boga','akrep_boga')],'09':[('15:00','13_ruya_kar','ruyada_kar'),('18:00','14_uyum_basak_balik','basak_balik'),('19:00','15_deneme_kis_rituel','kis_rituel')],'10':[('13:00','13_gokyuzu_saturn_duz','saturn_duz'),('15:00','14_ozel_regaip_kandili','regaip_kandili'),('18:00','15_uyum_boga_oglak','boga_oglak')],'11':[('13:00','13_deneme_gizli_yetenek','gizli_yetenek'),('18:00','14_uyum_aslan_akrep','aslan_akrep'),('20:00','15_tarot_yildiz','tarot_yildiz')],'08':[('12:00','13_tarot_denge','tarot_denge'),('15:00','14_gokyuzu_yeniay_yay','yeniay_yay'),('18:00','15_uyum_yengec_oglak','yengec_oglak')]}
M=json.load(open(f'/home/claude/gunluk{DD}/metin.json'));X=json.load(open('/home/claude/yeni3/paylas_ara.json'))
AD={'koc':('Koç','♈','koçburcu','koç'),'boga':('Boğa','♉','boğaburcu','boğa'),'ikizler':('İkizler','♊','ikizlerburcu','ikizler'),'yengec':('Yengeç','♋','yengeçburcu','yengeç'),'aslan':('Aslan','♌','aslanburcu','aslan'),'basak':('Başak','♍','başakburcu','başak'),'terazi':('Terazi','♎','teraziburcu','terazi'),'akrep':('Akrep','♏','akrepburcu','akrep'),'yay':('Yay','♐','yayburcu','yay'),'oglak':('Oğlak','♑','oğlakburcu','oğlak'),'kova':('Kova','♒','kovaburcu','kova'),'balik':('Balık','♓','balıkburcu','balık')}
GUN,G,KG=GUNLER[DD]
SIRA=list(AD);P=[];V='/home/claude/gozunotesi-medya/v'
for no,b in enumerate(SIRA,1):
  L=M[b];ad,em,ht,lo=AD[b];saat=f"09:{(no-1)*5:02d}";base=f"2026-12-{DD}_{saat.replace(':','')}_{b}_gunluk"
  d=f'/mnt/user-data/outputs/g{DD}d/{no:02d}_{b}'
  tags=[f"{lo} burcu",f"{lo} burcu günlük",f"{lo} burcu bugün",f"{lo} burcu {KG}",f"{KG} burç yorumları","günlük burç yorumları","bugün burçları neler bekliyor",f"{lo} burcu özellikleri",f"{lo} kadını","astroloji","burç yorumu","shorts"]
  P.append(dict(saat=saat,klasor=f'{no:02d}_{b}',video=f'{b}_gunluk.mp4',kapak=f'{b}_gunluk_instagram_kapak.jpg',src=f'{d}/{b}_gunluk.mp4',srck=f'{d}/{b}_gunluk_instagram_kapak.jpg',base=base,
   ig=f"{L[0]} {em}\n{ad} burcu {GUN} günlük yorumu\n{L[5]}\nEğlence amaçlıdır.\n#shortstory #astroloji #{ht} #günlükburç #gözünötesi",
   yt_baslik=f"{ad} Burcu Günlük Yorum {GUN} {em}",yt_aciklama=f"{L[0]}\n{ad} burcu için {GUN} günlük yorumu. {L[1]} {L[3]}\n{L[5]}\n\nEğlence amaçlıdır.\n\n#{ht} #günlükburç #burçyorumu #gözünötesi #shorts",yt_etiket=', '.join(tags)))
for saat,kl,k in EKS[DD]:
  x=X[k];d=f'/mnt/user-data/outputs/y3/{k}'
  P.append(dict(saat=saat,klasor=kl,video=f'{k}.mp4',kapak=f'{k}_instagram_kapak.jpg',src=f'{d}/{k}.mp4',srck=f'{d}/{k}_instagram_kapak.jpg',base=f"2026-12-{DD}_{saat.replace(':','')}_{k}",ig=x['ig'],yt_baslik=x['yt_baslik'],yt_aciklama=x['yt_aciklama'],yt_etiket=x['yt_etiket']))
for p in P:
  shutil.copy(p['src'],f"{V}/{p['base']}.mp4");shutil.copy(p['srck'],f"{V}/{p['base']}.jpg")
for p in P: p.pop('src');p.pop('srck')
json.dump(P,open(f'/home/claude/gozunotesi-medya/plan_2026-12-{DD}.json','w'),ensure_ascii=False,indent=1)
import html
S=[]
for p in P:
  S.append(f'<section><h2>{p["saat"]} · {p["video"][:-4]}</h2><video controls preload="none" playsinline poster="v/{p["base"]}.jpg" src="v/{p["base"]}.mp4"></video><pre>{html.escape(p["ig"])}</pre></section>')
H=f'<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{GUN} · İnceleme</title><style>body{{font-family:system-ui;background:#0b1230;color:#f3e6c0;margin:0;padding:12px}}section{{margin:0 0 28px}}video{{width:100%;max-width:420px;border-radius:12px;background:#000}}pre{{white-space:pre-wrap;font-size:14px;color:#ddd}}h2{{font-size:18px;color:#e8c46a}}</style></head><body><h1>{GUN} · 15 video</h1>{"".join(S)}</body></html>'
open(f'/home/claude/gozunotesi-medya/{DD}aralik.html','w').write(H);print(len(P))
