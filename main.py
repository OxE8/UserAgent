import subprocess, random

class UsrAGnt:
    
    def __init__(self):
        print(self.UserXngt())
    
    def getprop(self, prop):
        try:
            return subprocess.check_output(f"getprop {prop}", shell=True).decode('utf-8').strip()
        except:
            return ""
    
    #/ SIM MAINTENANCE
    
    def sim(self):
        operators = self.getprop("gsm.operator.alpha")
        default_sims = ["Grameenphone","Robi","Banglalink","Teletalk","Airtel"]
        
        if (not operators or "No service" in operators or "Unknown" in operators or "," not in operators):
            return random.choice(default_sims), random.choice(default_sims)
        
        try:
            fbcr = operators.split(',')
            fbcr1 = fbcr[0].strip()
            fbcr2 = fbcr[1].strip() if len(fbcr) > 1 else fbcr[0].strip()
            if not fbcr1 or not fbcr2:
                raise ValueError
            return fbcr1, fbcr2
        except:
            return random.choice(default_sims), random.choice(default_sims)
    
    #/ BUILD VERSION
    
    def buildvers(self):
        build = self.getprop("ro.build.id")
        
        if not build:
            return random.choice(["SP1A.", "TP2A.", "TP1A.", "RKQ1.", "RP1A.", "TQ3A.", "TD2A.", "TD4A.", "SP2A.", "SD2A.", "SQ3A.", "RD2A.", "RQ3A.", "QD4A.", "QQ3A.", "QP1A.", "PQ3B.", "PD2A.", "PPR2.", "PPR1.", "OPM8.", "OPR6."])+str(random.randint(222222, 777777))+"."+str(random.randint(1, 30)).zfill(3)
        
        try:
            parts = build.split(".")
            middle = parts[1]
            length = len(middle)
            start = int("2" * length)
            end = int("7" * length)
            parts[1] = str(random.randint(start, end))
            return ".".join(parts)
        except:
            return build
    
    #/ ANDROID VERSION
    
    def vrsion(self):
        fbsv = self.getprop("ro.build.version.release")
        
        if not fbsv:
            fbsv = str(random.randint(9,15))
        
        return fbsv
    
    #/ ARCHITECTURE 
    
    def arctecure(self):
        fbca = self.getprop("ro.product.cpu.abilist")
        
        if not fbca:
            fbca = random.choice(["arm64-v8a:null", "arm64-v8a", "arm64-v8a:armeabi-v7a:armeabi"])
        
        return fbca
    
    #/ LOCAL
    
    def local(self):
        fblc = self.getprop("persist.sys.locale")
        
        if not fblc:
            fblc = self.getprop("ro.product.locale")
    
        if not fblc:
            fblc = random.choice(["en_US","en_GB","en_IN","en_AU","en_CA","bn_IN","hi_IN","ur_PK","id_ID","vi_VN","th_TH","ar_AR","tr_TR","fr_FR","de_DE","it_IT","es_ES","pt_BR"])
        
        return fblc.replace("-", "_")
   
   #/ FBMF, FBBD, FBSV
   
    def samsung(self):
        samsungmodelT = ['SM-G991B', 'SM-G996B', 'SM-G998B', 'SM-A525F', 'SM-A526B', 'SM-A715F', 'SM-A736B', 'SM-A346E', 'SM-A226B', 'SM-M526B', 'SM-M536B', 'SM-M135F', 'SM-M336B', 'SM-F936B', 'SM-F711B', 'SM-S901B', 'SM-S906B', 'SM-S908B', 'SM-A047F', 'SM-A146P']
        return "samsung", "samsung", random.choice(samsungmodelT)
    
    def vivo(self):
        vivoModelT = ["vivo 1002T","vivo 1601","vivo 1603","vivo 1606A","vivo 1609","vivo 1610","vivo 1611","vivo 1612","vivo 1613","vivo 1707","vivo 1713","vivo 1714","vivo 1716","vivo 1718","vivo 1719","vivo 1720","vivo 1723","vivo 1724","vivo 1726","vivo 1727","vivo 1730","vivo 1801","vivo 1802","vivo 1803","vivo 1804","vivo 1805","vivo 1806","vivo 1807","vivo 1808i","vivo 1809","vivo 1811","vivo 1812","vivo 1813","vivo 1814","vivo 1816","vivo 1817","vivo 1818","vivo 1819","vivo_1820","vivo 1820","vivo 1823","vivo 1835","vivo 1851","vivo 1901","vivo 1902","vivo 1902_19","vivo 1904","vivo 1906","vivo 1907","vivo 1907_19","vivo 1908","vivo 1908_19","vivo 1909","vivo 1910","vivo 1912","vivo 1913","vivo 1914","vivo 1915","vivo 1916","vivo 1917","vivo 1918","vivo 1919","vivo 1920","vivo 1921","vivo 1933","vivo 1935","vivo 1937","vivo 1938","vivo 1951","vivo_1951","vivo 1906","vivo 1814","vivo 1915","vivo 1802","vivo 1811","vivo 1820","vivo 1827","vivo 1831","vivo 1837","vivo 1851","vivo 1855","vivo 1862","vivo 1876","vivo 1881","vivo 1887","vivo 1891","vivo 1893","vivo 1896","vivo 1901","vivo 1904","vivo 1907","vivo 1911","vivo 1917","vivo 1920","vivo 1921","vivo 1927","vivo 1933","vivo 1935","vivo 1937","vivo 1941","vivo 1943","vivo 1945","vivo 1946","vivo 1951","vivo 1955","vivo 1957","vivo 1959","vivo 1962","vivo 1965","vivo 1968","vivo 1971","vivo 1973","vivo 1975","vivo 1977","vivo 1981","vivo 1985","vivo 1987","vivo 1990","vivo 1993","vivo 1995"]
        return "vivo", "vivo", random.choice(vivoModelT)
    
    def realme(self):
        realmeModelT = ['RMX3560', 'RMX3561', 'RMX3393', 'RMX3366', 'RMX3310', 'RMX3311', 'RMX3261', 'RMX3265', 'RMX3511', 'RMX3501', 'RMX3502', 'RMX3471', 'RMX3271', 'RMX3473', 'RMX3085', 'RMX3195', 'RMX3191', 'RMX3357', 'RMX3301', 'RMX3307']
        return "Realme", "Realme", random.choice(realmeModelT)
    
    def huwai(self):
        HuwaiModelT = ['HUAWEI ANA-NX9', 'HUAWEI ELS-NX9', 'HUAWEI ELS-N29', 'HUAWEI ELS-NX0', 'HUAWEI JNY-LX1', 'HUAWEI JNY-L21', 'HUAWEI JNY-LX3', 'HUAWEI MRD-AL00', 'HUAWEI MRD-TL00', 'HUAWEI NLE-AL00', 'HUAWEI NLE-TL00', 'HUAWEI NOH-NX9', 'HUAWEI PPA-LX1', 'HUAWEI PPA-LX3', 'HUAWEI PRA-AL00', 'HUAWEI PRA-TL00', 'HUAWEI YAL-L21', 'HUAWEI YAL-AL00', 'HUAWEI YAL-L41', 'HUAWEI YAL-L41A']
        return "HUAWEI", "HUAWEI", random.choice(HuwaiModelT)
    
    def nokia(self):
        NokiaModelT = ['TA-1337', 'TA-1449', 'TA-1463', 'TA-1476', 'TA-1479', 'TA-1481', 'TA-1492', 'TA-1496', 'TA-1510', 'TA-1548', 'TA-1554', 'TA-1562', 'TA-1577', 'TA-1590', 'TA-1607', 'TA-1612', 'TA-1620', 'TA-1627', 'TA-1636', 'TA-1645']
        return "HMD Global", "Nokia", random.choice(NokiaModelT)
    
    def sony(self):
        sonyModelT = ['XQ-BC52', 'XQ-BC51', 'XQ-CC52', 'XQ-CC42', 'XQ-CC62', 'XQ-AS72', 'XQ-AS62', 'XQ-AS42', 'XQ-AU52', 'XQ-AU51', 'XQ-AU62', 'XQ-AU71', 'XQ-AU42', 'XQ-BE42', 'XQ-BE72', 'XQ-BE62', 'XQ-BE55', 'XQ-BE56', 'XQ-BE42', 'XQ-BE52']
        return "Sony", "Sony", random.choice(sonyModelT)
    
    def oppo(self):
        oppoModelT = ['CPH2339', 'CPH2375', 'CPH2381', 'CPH2417', 'CPH2421', 'CPH2467', 'CPH2471', 'CPH2483', 'CPH2307', 'CPH2387', 'CPH2365', 'CPH2431', 'CPH2205', 'CPH2247', 'CPH2356', 'CPH2269', 'CPH2385', 'CPH2449', 'PHT110', 'PGW110']
        return "OPPO", "OPPO", random.choice(oppoModelT)
    
    def infinix(self):
        InfinixModelT = ['Infinix X6815', 'Infinix X6815C', 'Infinix X6816', 'Infinix X6816C', 'Infinix X6821', 'Infinix X6823', 'Infinix X6825', 'Infinix X6826', 'Infinix X6827', 'Infinix X665B', 'Infinix X665E', 'Infinix X6716', 'Infinix X678B', 'Infinix X665', 'Infinix X665D', 'Infinix X6832', 'Infinix X6833', 'Infinix X690', 'Infinix X688C', 'Infinix X666']
        return "Infinix", "Infinix", random.choice(InfinixModelT)
    
    def oneplus(self):
        oneplusModelT = ['LE2113', 'LE2123', 'LE2133', 'NE2213', 'NE2215', 'CPH2411', 'CPH2413', 'CPH2447', 'CPH2437', 'CPH2461', 'CPH2481', 'GM1913', 'GM1911', 'IN2013', 'IN2023', 'KB2003', 'KB2005', 'DN2103', 'PGKM10', 'PJD110']
        return "OnePlus", "OnePlus", random.choice(oneplusModelT)
    
    def google(self):
        GoogleModelT = ["Pixel XL", "Pixel 2", "Pixel 2 XL","Pixel 3", "Pixel 3 XL", "Pixel 3a", "Pixel 3a XL","Pixel 4", "Pixel 4 XL", "Pixel 4a", "Pixel 4a 5G","Pixel 5", "Pixel 5a", "Pixel 5a 5G","Pixel 6", "Pixel 6 Pro", "Pixel 6a","Pixel 7", "Pixel 7 Pro", "Pixel 7a","Pixel 8", "Pixel 8 Pro", "Pixel 8a","Pixel 9", "Pixel 9 Pro", "Pixel 9 Pro XL","Pixel 6 XL", "Pixel 7 Ultra","Pixel 8 Ultra", "Pixel 8s", "Pixel 8s Pro","Pixel 9a", "Pixel 9 Ultra", "Pixel 9 Fold","Pixel 10", "Pixel 10 Pro", "Pixel 10 Ultra","Pixel 10a", "Pixel 10 Fold", "Pixel 10 XL",]
        return "Google", "google", random.choice(GoogleModelT)
    
    def techno(self):
        TecnoModelT = ['TECNO CA8j', 'TECNO CA8k', 'TECNO CA8l', 'TECNO CA8m', 'TECNO CA8n', 'TECNO CA9m', 'TECNO CA9n', 'TECNO CA9p', 'TECNO CA9q', 'TECNO CB2j', 'TECNO CB2k', 'TECNO CB2l', 'TECNO CB2m', 'TECNO CB2n', 'TECNO CB2p', 'TECNO CB2q', 'TECNO CB3j', 'TECNO CB3k', 'TECNO CB3l', 'TECNO CB3m']
        return "TECNO", "TECNO", random.choice(TecnoModelT)
    
    def lava(self):
        LavaModelT = ["Z1", "Z2", "Z2s", "Z3", "Z4", "Z6", "Z50", "Z60", "Z61", "Z61 Pro", "Z66", "Z70", "Z71", "Z80", "Z81", "Z90", "Z92", "Z93", "Z95", "Z97", "A1", "A3", "A5", "A7", "A9", "A32", "A44", "A50", "A52"]
        return "LAVA", "LAVA", random.choice(LavaModelT)
    
    def itel(self):
        ItelmodelT = ["Itel S32", "Itel S33", "Itel A665L", "Itel S661LP", "Itel S661L", "Itel A16", "Itel C671L", "Itel S661W", "Itel S662LCN", "Itel P663LN", "Itel P683L", "Itel A6610L", "Itel P663LN", "Itel W5006X", "Itel A507LVU", "Itel P10003L", "Itel L6502"]
        return "ITEL MOBILE LIMITED", "Itel", random.choice(ItelmodelT)
    
    def redmi(self):
        RedmiModelT = ['Redmi Note 11', 'Redmi Note 11 Pro', 'Redmi Note 11S', 'Redmi Note 12', 'Redmi Note 12 Pro', 'Redmi Note 13', 'Redmi Note 13 Pro', 'Redmi 10', 'Redmi 10C', 'Redmi 11 Prime', 'Redmi 12', 'Redmi 12C', 'Redmi Note 10', 'Redmi Note 10 Pro', 'Redmi Note 10S', 'Redmi Note 9']
        return "Xiaomi", "Redmi", random.choice(RedmiModelT)
    
    def poco(self):
        pocomodelT = ['POCO X4 Pro 5G', 'POCO F4', 'POCO X5 5G', 'POCO X5 Pro 5G', 'POCO F5', 'POCO F5 Pro', 'POCO M4 Pro 5G', 'POCO M5', 'POCO M5s', 'POCO X4 GT', 'POCO X3 Pro', 'POCO F3', 'POCO C55', 'POCO C65', 'POCO M6 Pro 5G', 'POCO X3 GT', 'POCO M4 Pro (4G)', 'POCO F4 GT', 'POCO M6', 'POCO C51']
        return "Xiaomi", "POCO", random.choice(pocomodelT)
    
    def asus(self):
        AsusModelT = ['ASUS_I007D', 'ASUS_I005DA', 'ASUS_I006D', 'ASUS_I004D', 'ASUS_I001DA', 'ASUS_X00TD', 'ASUS_X00TDB', 'ASUS_X00T_1', 'ASUS_Z01KD', 'ASUS_Z01KD_1', 'ASUS_Z01RD', 'ASUS_Z01RD_1', 'ASUS_Z01QD', 'ASUS_Z01QD_1', 'ASUS_Z01QD_2', 'ASUS_Z01HDA', 'ASUS_Z01HDA_1', 'ASUS_Z01MDA', 'ASUS_Z01MDA_1', 'ASUS_Z01QD_3']
        return "asus", "asus", random.choice(AsusModelT)
    
    def motorola(self):
        MotorolaModelT = ['moto g82', 'moto g71', 'moto g51', 'moto g31', 'moto g60', 'moto g100', 'moto edge 30', 'moto edge 20', 'moto edge 20 pro', 'moto one 5g ace', 'moto one 5g', 'moto g stylus 5g', 'moto g power 2022', 'moto g play 2021', 'moto g pure', 'moto g50', 'moto g30', 'moto e7 plus', 'moto e7 power', 'moto e6s']
        return "motorola", "motorola", random.choice(MotorolaModelT)
    
    def lge(self):
        LGeModelT = ["LG-H818", "LG-H815", "LG-H810", "LG-H811", "LG-H818P", "LG-H910", "LG-H930", "LG-H932", "LG-H933", "LG-H950", "LG-H955", "LG-H990", "LG-V20", "LG-V30", "LG-K10", "LG-K20", "LG-K30", "LG-K40", "LG-K41S", "LG-K50", "LG-K51S", "LG-K60", "LG-K61", "LG-K62", "LG-K71", "LG-K92", "LG-Q6", "LG-Q7", "LG-Q8", "LG-Q60", "LG-Q70", "LG-Q92", "LG-TP450", "LG-H901", "LG-H818P", "LG-H955", "LG-H990"]
        return "LGE", "lge", random.choice(LGeModelT)
    
    def wiko(self):
        wikomodelT = ["W-V5", "W-V5P", "W-Y80", "W-Y61", "W-Y52",  "W-J4", "W-PU30", "W-PU10", "W-UFP", "W-UF",  "W-H2", "W-R", "W-S2", "W-V4", "W-V4L",  "W-V4P", "W-UP", "W-PF4G", "W-P4G", "W-L4",  "W-T3", "W-R4G", "W-W", "W-DF", "W-RL",  "W-S", "W-HS", "W-HS", "W-L3", "W-C5",  "W-CK", "W-G", "W-UFL", "W-L", "W-R4G",  "W-F", "W-WIM", "W-WIML", "W-P3G", "W-V3",  "W-V3L", "W-V3P", "W-R", "W-H", "W-Y50",  "W-Y20", "W-Y40", "W-V2", "W-V2P", "W-UM",  "W-UFL", "W-P2", "W-S", "W-S", "W-CP2",  "W-CP", "W-HS", "W-HS", "W-HS", "W-DF",  "W-CP2", "W-CK", "W-UF", "W-Y40", "W-Y30",  "W-Y10", "W-Y50", "W-Y20", "W-Y30", "W-V3",  "W-V3P", "W-V3L", "W-F", "W-R", "W-H2",  "W-V4P", "W-PU20", "W-Y80", "W-UFP", "W-P4G",  "W-UM", "W-UFL", "W-P2", "W-CS", "W-C54G",  "W-Y60", "W-Y40", "W-Y20", "W-Y10", "W-Y30",  "W-L", "W-T", "W-CK", "W-F", "W-HP",  "W-HS", "W-HS", "W-DF", "W-CS2", "W-R",  "W-J", "W-S3", "W-Y80", "W-UF", "W-Y20"]
        return "Wiko", "wiko", random.choice(wikomodelT)
    
    def amazon(self):
        amazonmodelT = ["SD4930UR", "KFMUWI", "KFARWI", "KFMAWI", "B08MWL8", "B08L5M8", "B07KX1F1L6", "KFSOWI", "B00G1GR0XG", "KFTHWA", "B08C1FZ5KJ", "B01JX9Z0Z4", "B08H7RXN61", "B08H8GVZHQ", "B08H7RXN61", "B08FB1X4L6", "B01LYHHU7P", "B08FB1X4L6", "B08H7RXN61", "B08H8GVZHQ", "B09MYNR9HD", "B09MWLGWYX", "B08FB1X4L6", "B09MYNR9HD", "B08FB1X4L6", "B00G1GR0XG", "B07KX1F1L6", "B00KXS7IS6", "B08H7RXN61", "B01KXYA72C", "B08JZ1F4C1", "B07FJYZ9GQ", "B08FB1X4L6", "B08H8GVZHQ", "B08FB1X4L6", "B08FB1X4L6", "B01LYHHU7P", "B08H8GVZHQ", "B07KX1F1L6", "B00G1GR0XG", "B09MYNR9HD", "B07KX1F1L6", "B08FB1X4L6", "B00KXS7IS6", "B08C1FZ5KJ", "B08FB1X4L6", "B01LYHHU7P", "B08H8GVZHQ", "B07KX1F1L6", "B08FB1X4L6", "B00T5YH0JW", "B09MYNR9HD", "B08C1FZ5KJ", "B08FB1X4L6", "B08FB1X4L6", "B08H8GVZHQ", "B08FB1X4L6", "B08FB1X4L6", "B08MWL8", "B08H8GVZHQ", "B09MYNR9HD", "B08FB1X4L6", "B08C1FZ5KJ", "B08FB1X4L6", "B08H8GVZHQ", "B08H8GVZHQ", "B08H8GVZHQ", "B08H7RXN61", "B08FB1X4L6", "B08H8GVZHQ", "B08MWL8", "B08H8GVZHQ", "B08FB1X4L6", "B08FB1X4L6", "B08C1FZ5KJ", "B08C1FZ5KJ"]
        return "Amazon", "amazon", random.choice(amazonmodelT)
    
    def honor(self):
        HonorModelT = ['SEA-AL10', 'SEA-TL10', 'DAN-AL00', 'DAN-LX9', 'DAN-LX3', 'JAT-LX1', 'JAT-LX3', 'JNY-LX1', 'JNY-LX3', 'HLK-AL00', 'HLK-TL00', 'HLK-AL10', 'NNE-AN00', 'NNE-TN00', 'NNE-AL00', 'NNE-AN10', 'BKL-AL20', 'BKL-TL00', 'BKL-AL10', 'BKL-AL50']
        return "HUAWEI", "HONOR", random.choice(HonorModelT)
    
    def UserXngt(self):
        try:
            fbmf, fbbd, fbdv = self.samsung()
        except:
            fbmf, fbbd, fbdv = self.getprop("ro.product.manufacturer"), self.getprop("ro.product.brand"), self.getprop("ro.product.model")
        
        sim1, sim2 = self.sim()
        density = lambda: f"{{density={random.choice([2.0, 2.5, 3.0, 3.5, 4.0])},width={random.choice([720, 1080, 1440])},height={random.randint(1280, 2600)}}}"
        
        return f"[FBAN/FB4A;FBAV/{random.randint(320,420)}.0.0.{random.randint(20,60)}.{random.randint(80,200)};FBBV/{random.randint(100000000,999999999)};FBDM/{density()};FBLC/{self.local()};FBRV/{random.choice(['0', random.randint(0,500000000)])};FBCR/{random.choice([sim1, sim2])};FBMF/{fbmf};FBBD/{fbbd};FBPN/com.facebook.katana;FBDV/{fbdv};FBSV/{self.vrsion()};FBOP/1;FBCA/{self.arctecure()};]"

UsrAGnt()

