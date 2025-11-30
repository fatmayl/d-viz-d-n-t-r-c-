def döviz_dönüştürücü():
    
    print("-----DÖVİZ DÖNÜŞTÜRÜCÜ-----")
    print("Hoşgeldiniz, lütfen yapmak istediğiniz işlemi seçiniz:")
    print("1-TL->USD")
    print("2-TL->EURO")
    print("3-USD->TL")
    print("4-EURO->TL")
    
    x = int(input("Kullanıcı x değerini girsin: ")) 
    
    #sabit kurlar (Lütfen günlük kurlara göre güncelleyiniz.)
    usd_kur=36.00
    euro_kur=38.50
    
    if x==1:
        tl=float(input("Tl miktarını giriniz:"))
        sonuç=tl/usd_kur
        print("Sonuç:",sonuç,"USD")
        
    elif x==2:
        tl=float(input("Tl miktarını giriniz:"))
        sonuç=tl/euro_kur
        print("Sonuç:",sonuç,"EURO")
        
    elif x==3:
        usd=float(input("USD miktarını giriniz:"))
        sonuç=usd*usd_kur
        print("Sonuç:",sonuç,"TL")
        
    elif x==4:
        euro=float(input("EURO miktarını giriniz:"))
        sonuç=euro*euro_kur
        print("Sonuç:",sonuç,"TL")
        
    else:
        print("Hatalı işlem şeçtiniz.")
        
    devam=input("\n Yeni işlem yapmak istiyorsanız 't', çıkmak için 'ç' yazınız:")
    
    if devam=="t":
        print("\n")
        return döviz_dönüştürücü()
    else:
        print("Program sonlandırıldı.") 
        return

döviz_dönüştürücü()  
