# Writes review_overrides.csv: every flagged last-30 video, hand-reviewed.
import sys,glob,os,json,csv,re
sys.path.insert(0,'.');import yt_classify as c
titles={}
for f in glob.glob('../youtube_data/channels/*.json'):
    d=json.load(open(f))
    if d['channel']: titles[d['channel']['id']]=d['channel']['snippet']['title'].strip()
# per-video decisions: id -> (type, brand, note)
D={}
def d(ids,t,b,n=''):
    for i in ids.split(): D[i]=(t,b,n)
d('G_Ht1hT79Ts wSd7aKcztGs QTtqi0tAe40 C1CUa-need8','C','','rule false positive: no sponsor wording or code')
d('p9kGL82hL3Y wV87gTY0nCc','C','','rule false positive: music licence code')
d('mq0CphoA91c','C','','disclaimer says not sponsored')
d('Z0XnGkmFRlg','A','Dove'); d('H94XlLiKD_U GL_7f5aakN4 yTZ5i7SFSRk QKmN78toKmo SRDmKLQxMiM Tv0hmeZ8tBQ 2KJh42qacZY dQrBciWF6ls Se7fWHbE3SI','A','Coursera')
d('-F_y8ru0ZDc UAvSfcnuppc 95UckQ4s6Mw XLdhPRTCVv8 -9xIQf9S0JM f2Ja4ygrIZQ','A','Adobe')
d('TaYSOpjZQtQ','A','UNKNOWN BRAND','paid flag and #Ad in title; brand not read from text')
d('r2YBbhsUryw','A','Emma (mattress)'); d('repZgE0SIbU','A',"L'Oréal Paris")
d('UPDo1sczthk','A','The Derma Co'); d('RiNscPPCEpI','A','Dove'); d('gMReu_9lnDc XoiAHnCsJg8','A','Garnier')
d('B4gi-TvYW50','A','UNKNOWN BRAND','#AD #OGSunProtection #UltraSheer; check video for brand'); d('jLKXLDKayLU','A','Indulekha'); d('XwpfRVqqnac','A','Nivea')
d('S4Qs8HLG4YA','A','UNKNOWN BRAND','paid flag; sponsor not named in text')
d('WtoYQUc0AaY','A','Fiverr'); d('cW6Cpmq5vGw vbw3Vdb1OHw F2swWvoRHew','A','UNKNOWN BRAND','paid flag; sponsor not named in text'); d('-vwjRYSCZH0','A','Lilypad'); d('xoViYny6tsg','A','SwifDoo PDF')
d('KgM5Uiqwoi0','A','Lenovo / Intel'); d('K6iaUEHBenc','A','Apex Group'); d('h5K5xJx9DsQ','A','Vim'); d('KgMWf8YUHRo','A','Castrol Activ')
d('L4RJ-0PJrLw NsQ46zBJN7w','A','Cavern SMP','paid flag; brand taken from server promo in description'); d('GPSBZMc6JIU','A','Veltrix','paid flag; brand taken from server promo in description')
d('4zuhV3Bp_eI','A','Infinix'); d('WgD-0AM274I yMxd7Hb-Vyk','A','Airtel','')
d('yMxd7Hb-Vyk','A','UNKNOWN BRAND','paid flag and #Ad (GTA 6 Wi-Fi); brand not read from text')
d('jO9zqvw14ak','A','Closeup','brand from title'); d('Fr4hxr2NiDw','A','Maybelline'); d('TkOWZhHd9fg','A','Nivea')
d('fgi1vyme5YY','A','Bombay Shaving Company'); d('tYRfaRtxBes','A','Cosmic Byte'); d('wlpvDlHsRQQ _iY7GOS87WU C_oOdehdR6I','A','Bluehost')
d('tDmMeNq0aBc c0m5rGr_sM0 Jv9A9c0Aw30 MXXICaOgwDM VQiTpalrZlI JrpRDaUFeqg U1yTHh3LHBc','A','Nodecraft','standing discount code')
d('xo6FIB4J77Y','A','UNKNOWN BRAND','paid flag; 12/24-month plan coupon codes, check which host'); d('kyy-lILgkFw','A','Woxsen University'); d('LyPAuvAcAeA','A','UltaHost')
d('MOpqR_cc6eI','A','Wondershare (Filmora / PDFelement)'); d('3DX39M0FyJA','A','UNKNOWN BRAND','paid flag; sponsor behind bit.ly link'); d('Em6DThMCKac','A','Wondershare'); d('rvVp93qeYIM','A','Bosscoder Academy'); d('tuTtXpuLw1w','A','Great Learning'); d('xLeqM5Xgm0M','A','Simplilearn','paid flag; several courses linked, sponsor inferred from first link')
d('-gWhatstTFI','A','happn'); d('oZQbCwRU40M wxY7SOfdUPI VxdqVMN45Po','A','Odoo'); d('EedyZ4IFvgA','A','AI Fiesta')
d('NfdC5senN3o aacfsHAMiyY','A','TRESemmé'); d('2fEjgEO9f2o','A','The Artment')
d('u9TZaNcS6ec','A','UNKNOWN BRAND','promo code with ba-link.top reward link in creator comment; possible betting promotion, verify')
d('3AFrRpP3-5U HiU8sb2KUgk','A','TrueBalance (loan app)')
d('GH_pwqiFcrw','A','Amazon India (Skechers haul)'); d('aeOFe8qyjsM 9ID9vrKyw24','A','Tenxyou'); d('4q_yqipAjVk SA2vCNpOg90','A','Amazon (affiliate links)','multi-product affiliate links')
d('84zoviSqWK0 4fRaXb3a9kw','A','Wispr Flow'); d('mYb3jX163cw','A','Boltt x Flipkart'); d('oFWogDvH4pc','A','NVIDIA')
d('lZL056NvBng','B','Meesho')
d('G5MjjmQWYi4','A','Savana'); d('itwRPGjAqC0','A','UNKNOWN BRAND','paid flag; empty description'); d('QBYmJb8RWuU R62AqyeUlgc','A','UNKNOWN BRAND','paid flag and #ad; brand not named in text')
d('2wwIjWx3Y4o','C','','multi-product buying links, not a single-brand integration')
d('QpeaBGR4QRM','C','','link to the TV show they appeared on'); d('2xmi9hG-Mlg iZaYByPWxzs','C','','own website')
d('r2IRQk4D930','B','Traya'); d('5gs93tqaXuY Kc_b4smqs5s','B','Nature Sure'); d('bH14OTfWaJ4','B','Bobble Keyboard'); d('MUz9rBUGTtg','B','Lilypad')
d('mLal8zID6yI 13wTQ6R0e7Q i3R1-HQeWRw y32Xn6eZnLU tV1D925KPF4 9IqEwjZ5sXE exCUM3w-4TQ xdj6qezjFCI','B','MOBA Legends 5v5')
d('wxrOk6s6x8w bqPYDxWDyMI','B','My11Circle','real-money fantasy gaming'); d('tXkWSlM9aeo','B','Ludo Money','real-money gaming app'); d('cQOLMgzqRQ8','B','Country Delight'); d('bW5jK2PqQHs','B','WinZO','real-money gaming app'); d('ItJz5XFeEUM','B','magicpin'); d('hDCPpNya4Dc','B','Livpure')
d('TDC9E_GVg9g','B','Capcom'); d('HFs9TKpn5HQ','B','CraftCorps'); d('F4HIG0M5y9I','B','Cosmic Byte'); d('gUd9u1PSr1Y','B','Dreame'); d('fwh9S1slkQU','B','Hone')
d('PVomR1tccoM','B','Lakmé'); d('TWBhx_zZDy0','B','Netflix India'); d('61WQ1HuCw2E','B','GOC (cricket game)','Steam link with creator tracking'); d('v-8L4-uCybQ Jfn8XFXnK5c','B','Hitwicket'); d('dQ3RhQxO1Bc','B','INDmoney')
d('C-D0819_pkU 3Gf-XFnfOC4 5LWOjcfxlaw','B','Flipkart'); d('uK6ISqATSCY','B','Samsung / Amazon'); d('_le2kiOorF4','B','HP'); d('33qUIl3dOdQ','B','Dreame'); d('XdGWRc3QwC8','B','GIGABYTE'); d('ssU1lwO59nw','B','Lenovo / AMD / NVIDIA')
rows=[];unrev=[]
for f in glob.glob('../youtube_data/videos/*.json'):
    cid=os.path.basename(f)[:-5];v,last,old=c.channel_audit(cid,{})
    for x in last:
        i=x['id'];dec=D.get(i)
        if cid and titles[cid].lower().startswith('be a programmer') and x['type']!='C':
            dec=('C','','own product: DataX bootcamp coupon / sale (Data With Anurag is the creator\'s own brand)')
        if not dec and titles[cid].lower().startswith('tuniaa') and x['type']!='C':
            dec=('B','Meesho','creator comment carries an affiliate-collection link; no disclosure wording')
        if not dec and x['type']!='C': unrev.append((titles[cid],i,x['type'],x['title'][:60],x['proof'][0][1][:150]))
        if dec: rows.append((i,*dec))
with open('review_overrides.csv','w',newline='',encoding='utf-8') as g:
    w=csv.writer(g);w.writerow(['video_id','type','brand','note']);w.writerows(rows)
print(len(rows),'reviewed;','unreviewed',len(unrev))
for u in unrev: print(u)
