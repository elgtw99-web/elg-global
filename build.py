# -*- coding: utf-8 -*-
"""E.L.G 外貿網站產生器。改完下面的 CONFIG 或文案後執行： python build.py"""
import html, json, pathlib

# ===== 聯絡方式（拿到資料後填這裡，再重新執行）=====
CONFIG = {
    "email": "elgbeauty99@gmail.com",  # 例： export@yourdomain.com
    "whatsapp": "886915675910",  # 國碼+號碼，只放數字，例： 886912345678
    "linkedin": "https://www.linkedin.com/in/家榮-寧-215066140",  # 完整網址，例： https://www.linkedin.com/in/xxxx
    "form_endpoint": "",  # 選填：Formspree 等表單服務網址；留空＝用訪客的 Email 軟體寄出
}

ROOT = pathlib.Path(__file__).parent
O = "https://oem-mask.com.tw/wp-content/uploads/"
Q = "https://image-cdn-flare.qdm.cloud/q60d4bf275a1cc/image/data/"
G = "https://www.elgvip.com.tw/upload/"

LANGS = {"en": ("English", ""), "ja": ("日本語", "ja/"), "vi": ("Tiếng Việt", "vi/")}


def t(en, ja, vi):
    return {"en": en, "ja": ja, "vi": vi}


T = {
 "title": t("E.L.G Taiwan | ISO 22716 Skincare & Sheet Mask OEM/ODM Manufacturer",
            "E.L.G 台湾｜ISO 22716認証 化粧品・フェイスマスクOEM/ODMメーカー",
            "E.L.G Đài Loan | Nhà máy gia công mỹ phẩm & mặt nạ OEM/ODM đạt ISO 22716"),
 "desc": t("Taiwan cosmetics factory: sheet masks, serums, creams and cleansers. OEM, ODM and private label with ISO 22716 GMP production.",
           "台湾の化粧品工場。フェイスマスク、美容液、クリーム、洗顔料のOEM・ODM・プライベートブランドに対応。ISO 22716 GMP製造。",
           "Nhà máy mỹ phẩm Đài Loan: mặt nạ, serum, kem dưỡng, sữa rửa mặt. Gia công OEM, ODM, nhãn riêng theo chuẩn GMP ISO 22716."),
 "nav_factory": t("Factory", "工場", "Nhà máy"),
 "nav_services": t("OEM / ODM", "OEM / ODM", "OEM / ODM"),
 "nav_products": t("Products", "製品", "Sản phẩm"),
 "nav_contact": t("Contact", "お問い合わせ", "Liên hệ"),
 "cta": t("Request a Quote", "お見積り依頼", "Yêu cầu báo giá"),
 "eyebrow": t("Made in Taiwan · OEM · ODM · Private Label", "台湾製造 · OEM · ODM · プライベートブランド", "Sản xuất tại Đài Loan · OEM · ODM · Nhãn riêng"),
 "h1": t("Your skincare brand, manufactured in Taiwan", "あなたのブランドを、台湾の工場から", "Thương hiệu mỹ phẩm của bạn, sản xuất tại Đài Loan"),
 "lead": t("E.L.G is a factory-direct partner for sheet masks and skincare, from formulation and packaging to documentation and filling under ISO 22716 cosmetic GMP.",
           "E.L.Gはフェイスマスクとスキンケアの工場直取引パートナーです。処方開発から包装、書類作成、ISO 22716（化粧品GMP）に基づく製造まで一貫して対応します。",
           "E.L.G là đối tác trực tiếp từ nhà máy cho mặt nạ và sản phẩm chăm sóc da: từ công thức, bao bì, hồ sơ đến sản xuất theo GMP mỹ phẩm ISO 22716."),
 "see": t("View products", "製品を見る", "Xem sản phẩm"),
 "s1": t("Company established", "会社設立", "Năm thành lập"),
 "s2": t("Cosmetic GMP (AFNOR)", "化粧品GMP（AFNOR）", "GMP mỹ phẩm (AFNOR)"),
 "s3": t("Sheet mask MOQ (pcs)", "マスク最小ロット（枚）", "MOQ mặt nạ (miếng)"),
 "s4": t("Bottled product MOQ", "ボトル製品最小ロット（本）", "MOQ sản phẩm đóng chai"),
 "f_h": t("A manufacturer, not a middleman", "仲介ではなく、製造元です", "Nhà sản xuất, không qua trung gian"),
 "f_p": t("E.L.G International was established in Tainan, Taiwan in 2011. R&D, production, packaging and regulatory documentation are handled by one team.",
          "E.L.Gは2011年に台湾・台南で設立されました。研究開発、製造、包装、薬事書類まで一つのチームが担当します。",
          "E.L.G được thành lập tại Đài Nam, Đài Loan năm 2011. Một đội ngũ phụ trách trọn vẹn nghiên cứu, sản xuất, đóng gói và hồ sơ pháp lý."),
 "showroom": t("Our showroom in Tainan, Taiwan", "台湾・台南の自社ショールーム", "Phòng trưng bày của chúng tôi tại Đài Nam, Đài Loan"),
 "video_h": t("Factory video", "工場紹介動画", "Video giới thiệu nhà máy"),
 "video_note": t("Subtitles appear below the video.", "字幕（英語・ベトナム語）は動画の下に表示されます。", "Phụ đề hiển thị bên dưới video."),
 "q_h": t("Quality you can document", "書類で示せる品質", "Chất lượng có hồ sơ chứng minh"),
 "cert_h": t("ISO 22716:2007 certificate", "ISO 22716:2007 認証書", "Chứng nhận ISO 22716:2007"),
 "cert_no": t("Certificate No.", "認証番号", "Số chứng nhận"),
 "cert_by": t("Certification body", "認証機関", "Tổ chức chứng nhận"),
 "cert_scope_l": t("Certified scope", "認証範囲", "Phạm vi chứng nhận"),
 "cert_scope": t("Manufacture of cosmetics (liquids, emulsions)", "化粧品（液剤・乳剤）の製造", "Sản xuất mỹ phẩm (dạng lỏng, nhũ tương)"),
 "cert_site_l": t("Certified site", "認証対象所在地", "Địa điểm được chứng nhận"),
 "cert_site": t("No. 600, Zhaixing 2nd Street, Jiali District, Tainan City, Taiwan", "台湾 台南市佳里区宅興二街600号", "Số 600, đường Zhaixing 2, quận Jiali, thành phố Đài Nam, Đài Loan"),
 "cert_valid_l": t("Validity", "有効期間", "Hiệu lực"),
 "cert_view": t("View full size", "拡大して見る", "Xem cỡ lớn"),
 "capsule": t("Single-dose capsules", "使い切りカプセル", "Viên nang một liều"),
 "svc_h": t("What we can make for you", "対応カテゴリー", "Chúng tôi có thể sản xuất"),
 "proc_h": t("From idea to shipment", "企画から出荷まで", "Từ ý tưởng đến giao hàng"),
 "moq_h": t("Minimum order quantities", "最小ロット", "Số lượng đặt hàng tối thiểu"),
 "moq_note": t("Reference figures. Final MOQ, lead time and price depend on formula, packaging and destination market.",
               "上記は参考値です。最小ロット・納期・価格は処方、包装、仕向地により異なります。",
               "Số liệu tham khảo. MOQ, thời gian giao và giá tùy thuộc công thức, bao bì và thị trường đích."),
 "her_h": t("Tainan Heritage Mask Collection", "台南ご当地マスクコレクション", "Bộ sưu tập mặt nạ đặc sản Đài Nam"),
 "her_p": t("Seven sheet masks inspired by local specialities of Tainan, ready for distributors and gift retail.",
            "台南の特産品から着想を得た7種のシートマスク。代理店販売やギフト向けに。",
            "Bảy loại mặt nạ lấy cảm hứng từ đặc sản Đài Nam, phù hợp cho nhà phân phối và quà tặng."),
 "line_h": t("Product catalogue", "製品カタログ", "Danh mục sản phẩm"),
 "line_p": t("Choose a category. Tap “Inquire” on any item to add it to your inquiry.", "カテゴリーを選び、気になる製品の「問い合わせる」を押してください。", "Chọn danh mục. Bấm “Hỏi hàng” ở sản phẩm bạn quan tâm."),
 "also": t("Also available (photos on request)", "その他の対応製品（写真はお問い合わせください）", "Sản phẩm khác (gửi ảnh theo yêu cầu)"),
 "cat_h": t("Categories", "カテゴリー", "Danh mục"),
 "all": t("All", "すべて", "Tất cả"),
 "inq": t("Inquire", "問い合わせる", "Hỏi hàng"),
 "c_h": t("Tell us about your project", "ご相談内容をお聞かせください", "Hãy cho chúng tôi biết dự án của bạn"),
 "c_p": t("Share the product type, quantity and target market so we can prepare a useful reply.",
          "製品の種類、数量、販売国をお知らせいただくと、的確にご回答できます。",
          "Vui lòng cho biết loại sản phẩm, số lượng và thị trường để chúng tôi phản hồi chính xác."),
 "name": t("Your name", "お名前", "Họ tên"),
 "company": t("Company", "会社名", "Công ty"),
 "mail": t("Email", "メールアドレス", "Email"),
 "country": t("Country / Region", "国・地域", "Quốc gia / Khu vực"),
 "type": t("Cooperation type", "ご希望の取引形態", "Hình thức hợp tác"),
 "ptype": t("Product or category", "製品・カテゴリー", "Sản phẩm / danh mục"),
 "qty": t("Estimated quantity", "予定数量", "Số lượng dự kiến"),
 "msg": t("Message", "お問い合わせ内容", "Nội dung"),
 "send": t("Send inquiry", "送信する", "Gửi yêu cầu"),
 "pending": t("to be added", "準備中", "sắp cập nhật"),
 "sent": t("Thank you. Your inquiry has been sent.", "送信しました。ありがとうございます。", "Cảm ơn bạn. Yêu cầu đã được gửi."),
 "mailopen": t("Your email app should open with the inquiry. Please press send there.", "メールソフトが開きます。内容を確認して送信してください。", "Ứng dụng email sẽ mở ra. Vui lòng bấm gửi tại đó."),
 "nomail": t("Online inquiry is not active yet. Please contact us by phone.", "フォームは準備中です。お電話でご連絡ください。", "Biểu mẫu chưa hoạt động. Vui lòng liên hệ qua điện thoại."),
 "fail": t("Sending failed. Please contact us by email or WhatsApp.", "送信に失敗しました。メールまたはWhatsAppでご連絡ください。", "Gửi không thành công. Vui lòng liên hệ qua email hoặc WhatsApp."),
 "company_name": t("E.L.G International Trading Co., Ltd.", "E.L.G International Trading Co., Ltd.（依洛嘉國際實業有限公司）", "E.L.G International Trading Co., Ltd."),
 "address": t("No. 571-29, Jiaxing Village, Jiali District, Tainan City, Taiwan", "台湾 台南市佳里区佳興里佳興571-29号", "Số 571-29, Jiaxing, quận Jiali, thành phố Đài Nam, Đài Loan"),
 "hours": t("Mon–Fri 09:00–17:00 (UTC+8)", "月～金 09:00～17:00（台湾時間）", "Thứ 2–6, 09:00–17:00 (giờ Đài Loan)"),
}

QUALITY = [
 t(("ISO 22716:2007", "Cosmetic Good Manufacturing Practices, certified by AFNOR ASIA in September 2024."),
   ("ISO 22716:2007", "化粧品の製造管理基準（GMP）。2024年9月にAFNOR ASIAの認証を取得。"),
   ("ISO 22716:2007", "Thực hành sản xuất tốt mỹ phẩm, được AFNOR ASIA chứng nhận tháng 9/2024.")),
 t(("Controlled process", "GMP management from raw material control through production to finished-goods release."),
   ("工程管理", "原料管理から製造、出荷判定までGMPに沿って管理します。"),
   ("Kiểm soát quy trình", "Quản lý theo GMP từ nguyên liệu, sản xuất đến xuất xưởng thành phẩm.")),
 t(("Safety documentation", "In-house safety assessor support for Product Information Files (PIF) under Taiwan regulations."),
   ("安全性書類", "社内の安全性署名担当者が、台湾法規に基づく製品情報ファイル（PIF）を支援します。"),
   ("Hồ sơ an toàn", "Chuyên viên đánh giá an toàn nội bộ hỗ trợ hồ sơ thông tin sản phẩm (PIF) theo quy định Đài Loan.")),
]

CATS = [
 ("a", t("Sheet & gel masks", "シート・ジェルマスク", "Mặt nạ giấy & gel")),
 ("b", t("Cleansers", "洗顔・クレンジング", "Sữa rửa mặt, tẩy trang")),
 ("c", t("Toners & lotions", "化粧水・乳液", "Nước hoa hồng & lotion")),
 ("d", t("Serums & essences", "美容液", "Serum & tinh chất")),
 ("e", t("Creams & repair care", "クリーム・集中ケア", "Kem & phục hồi")),
 ("f", t("Body care", "ボディケア", "Chăm sóc cơ thể")),
 ("g", t("Exfoliators", "角質ケア", "Tẩy tế bào chết")),
 ("h", t("Color cosmetics", "メイクアップ", "Trang điểm")),
 ("i", t("Soaps, powders, fragrance", "石けん・パウダー・香水", "Xà phòng, phấn, nước hoa")),
 ("j", t("Salon professional", "サロン専売品", "Chuyên dụng salon")),
]

STEPS = [
 t(("Product planning", "Define customers, positioning, items, packaging and budget."), ("商品企画", "ターゲット、コンセプト、品目、包装、予算を決定。"), ("Lập kế hoạch", "Xác định khách hàng, định vị, sản phẩm, bao bì và ngân sách.")),
 t(("Formula & sampling", "Choose a proven formula or develop your own, then sample and check stability."), ("処方・試作", "既存処方の選択または新規開発、試作と安定性確認。"), ("Công thức & mẫu thử", "Chọn công thức có sẵn hoặc phát triển riêng, làm mẫu và kiểm tra độ ổn định.")),
 t(("Packaging & labels", "Container selection and label content. Design service quoted separately."), ("包装・表示", "容器の提案と表示内容の整備。デザインは別途見積り。"), ("Bao bì & nhãn", "Tư vấn chai lọ và nội dung nhãn. Thiết kế báo giá riêng.")),
 t(("GMP production", "Filling and packing under GMP management. Certified scope: liquids and emulsions."), ("GMP製造", "GMP管理のもとで充填・包装。認証範囲：液剤・乳剤。"), ("Sản xuất GMP", "Chiết rót, đóng gói theo quản lý GMP. Phạm vi chứng nhận: dạng lỏng và nhũ tương.")),
 t(("Documentation", "PIF preparation and Taiwan product registration. Ask us what your market requires."), ("書類作成", "PIF作成と台湾での製品登録。仕向国の要件はご相談ください。"), ("Hồ sơ", "Lập PIF và đăng ký sản phẩm tại Đài Loan. Hãy trao đổi yêu cầu của thị trường bạn.")),
 t(("Shipment & follow-up", "Delivery arrangement and support for repeat and larger orders."), ("出荷・フォロー", "納品手配と、追加・増量発注のサポート。"), ("Giao hàng & hỗ trợ", "Sắp xếp giao hàng, hỗ trợ đơn lặp lại và mở rộng.")),
]

MOQ = [
 (t("Sheet masks and eye masks", "シートマスク・アイマスク", "Mặt nạ mặt và mắt"), t("from 1,000 pcs", "1,000枚から", "từ 1.000 miếng")),
 (t("Creams, lotions, emulsions, serums in your packaging", "クリーム・化粧水・乳液・美容液（自社ブランド包装）", "Kem, lotion, sữa dưỡng, serum với bao bì riêng"), t("from 500 bottles", "500本から", "từ 500 chai")),
 (t("Professional-use bulk (1,000 ml bottles)", "業務用（1,000mlボトル）", "Hàng chuyên dụng (chai 1.000 ml)"), t("from 5 kg", "5kgから", "từ 5 kg")),
]

HERITAGE = [
 ("GoodsStyle/Goods_6b066177e6834", t("Sea Salt Mineral Balancing Mask", "海塩ミネラル バランシングマスク", "Mặt nạ cân bằng khoáng muối biển")),
 ("GoodsStyle/Goods_6b0660794397b", t("Fish Collagen Firming Mask", "フィッシュコラーゲン ハリマスク", "Mặt nạ săn chắc collagen cá")),
 ("GoodsStyle/Goods_6b065ff704fa3", t("Pomelo Vitamin C Brightening Mask", "文旦ビタミンC 透明感マスク", "Mặt nạ sáng da bưởi vitamin C")),
 ("Goods/Goods_6b065e825c3e2", t("Carrot Root Antioxidant Mask", "にんじん エイジングケアマスク", "Mặt nạ chống oxy hóa cà rốt")),
 ("GoodsStyle/Goods_6b065d6d0c34f", t("Honey Revitalizing Mask", "はちみつ うるおいマスク", "Mặt nạ tái sinh sức sống mật ong")),
 ("GoodsStyle/Goods_6b065cedd5aaf", t("Lotus Brightening Mask", "蓮の花 透明感マスク", "Mặt nạ sáng da hoa sen")),
 ("Goods/Goods_6ae45c4ce67e7", t("Burdock Root Purifying Mask", "ごぼう 毛穴すっきりマスク", "Mặt nạ thanh lọc ngưu bàng")),
]

CATALOG = json.loads((ROOT / "catalog.json").read_text(encoding="utf-8"))
# 首頁輪播：只用白底實拍照。(catalog.json 英文品名, 縮放倍率, 垂直位移%)
# 依各張照片的產品範圍調整，讓每張的產品都佔框高約 72%、上下置中
HERO = [('Hydrating Peptide Serum, 30 ml', 1.22, 1.2), ('Soothing Peptide Serum, 30 ml', 1.22, 1.2), ('Radiance Peptide Serum, 30 ml', 1.22, 1.2), ('Firming Peptide Serum, 30 ml', 1.22, 1.2)]

# 工廠影片（自家 YouTube 頻道）。字幕依畫面文字與內容撰寫：(開始秒, 結束秒, 英文, 越南文)
VIDEO_ID = "qeTNADGPAuo"
CUES = [
 (0, 4.2, "E.L.G International Trading Co., Ltd.", "Công ty TNHH E.L.G International Trading"),
 (4.2, 7, "Quality assurance · Professional OEM · Efficient production · Custom service", "Đảm bảo chất lượng · Gia công chuyên nghiệp · Sản xuất hiệu quả · Dịch vụ theo yêu cầu"),
 (7, 12, "Filling equipment at work", "Thiết bị chiết rót đang vận hành"),
 (12, 15, "Our production area and equipment", "Khu vực sản xuất và thiết bị của chúng tôi"),
 (15, 18.4, "Production line in operation", "Dây chuyền sản xuất đang hoạt động"),
 (18.4, 21.3, "Sheet mask OEM – from 1,000 pieces", "Gia công mặt nạ – từ 1.000 miếng"),
 (21.3, 24.3, "Professional salon products in bulk", "Sỉ sản phẩm chuyên dụng cho salon"),
 (24.3, 27.6, "Time capsules wholesale – from 1,000 capsules", "Sỉ viên nang dưỡng da – từ 1.000 viên"),
 (27.6, 31, "Create your own brand", "Xây dựng thương hiệu riêng của bạn"),
 (31, 35, "Sheet masks", "Mặt nạ giấy"),
 (35, 37, "Hand and foot masks", "Mặt nạ tay và chân"),
 (37, 41, "Skincare capsules", "Viên nang dưỡng da"),
 (41, 43, "Eye masks", "Mặt nạ mắt"),
 (43, 45, "Lip masks", "Mặt nạ môi"),
 (45, 47, "Neck masks", "Mặt nạ cổ"),
 (47, 49, "Eye patches", "Miếng dán mắt"),
 (49, 53, "Creams and serums", "Kem dưỡng và serum"),
 (53, 55, "Lip color", "Son môi"),
 (55, 57, "Toners and skincare series", "Nước hoa hồng và bộ dưỡng da"),
 (57, 59, "Essential oils", "Tinh dầu"),
 (59, 61.5, "Fragrances", "Nước hoa"),
 (61.5, 63, "A wide product range", "Danh mục sản phẩm đa dạng"),
 (63, 68.2, "E.L.G – your manufacturing partner in Taiwan", "E.L.G – đối tác sản xuất của bạn tại Đài Loan"),
]


def srt(col):
    ts = lambda x: "00:%02d:%02d,%03d" % (x // 60, int(x) % 60, round(x * 1000) % 1000)
    return "\n".join(f"{n}\n{ts(c[0])} --> {ts(c[1])}\n{c[col]}\n" for n, c in enumerate(CUES, 1))


(ROOT / "subtitles").mkdir(exist_ok=True)
for col, code in ((2, "en"), (3, "vi")):
    (ROOT / "subtitles" / f"elg-factory-{code}.srt").write_text(srt(col), encoding="utf-8")

TYPES = [t("OEM (my formula / specification)", "OEM（処方・仕様持ち込み）", "OEM (công thức của tôi)"),
         t("ODM (develop for me)", "ODM（開発から依頼）", "ODM (phát triển giúp tôi)"),
         t("Private label (ready formulas)", "プライベートブランド（既存処方）", "Nhãn riêng (công thức có sẵn)"),
         t("Distribute E.L.G products", "E.L.G製品の代理販売", "Phân phối sản phẩm E.L.G"),
         t("Other", "その他", "Khác")]


def page(lang):
    e = html.escape
    by = {i["en"]: i for c in CATALOG for i in c["items"]}
    chips = lambda items: "".join(f'<a href="#contact" data-product="{e(i[lang])}">{e(i[lang])}</a>' for i in items)
    r = lambda k: e(T[k][lang])
    up = "../" if LANGS[lang][1] else ""
    langs = "".join(
        f'<a href="{up}{p}index.html"{" aria-current=page" if k == lang else ""} lang="{k}">{n}</a>'
        for k, (n, p) in LANGS.items())
    card = lambda src, name: (
        f'<article class="card"><img src="{src}" alt="{e(name)}" loading="lazy"><h3>{e(name)}</h3>'
        f'<a href="#contact" data-product="{e(name)}">{r("inq")} →</a></article>')

    def media(p):
        if p.get("crop"):
            return f'<div class="crop" role="img" aria-label="{e(p[lang])}" style="background-image:url({p["img"]});{p["crop"]}"></div>'
        src = up + p["img"] if p["img"].startswith("img/") else p["img"]
        return f'<img src="{src}" alt="{e(p[lang])}" loading="lazy">'

    def vial_panel(p):
        # 沒有夠好的實拍照前，用線條瓶身圖示取代廣告圖
        icon = (f'<svg viewBox="0 0 24 56" aria-hidden="true" style="color:{p["tone"]}"><rect x="7" y="2" width="10" height="7" rx="1.5"/>'
                '<path d="M8 9v5c-3 2-5 4-5 8v28a4 4 0 0 0 4 4h10a4 4 0 0 0 4-4V22c0-4-2-6-5-8V9"/><path class="fill" d="M3.8 28h16.4v22a3 3 0 0 1-3 3H6.8a3 3 0 0 1-3-3z"/></svg>')
        return f'<article class="vials"><header>{icon}<h4>{e(p[lang])}</h4></header><div class="rows">{chips(p["items"])}</div></article>'

    def group(c):
        packs = "".join(
            vial_panel(p) if p.get("plain") else
            f'<article class="pack">{media(p)}<div><h4>{e(p[lang])}</h4><div class="chips">{chips(p["items"])}</div></div></article>'
            for p in c["packs"])
        grid = f'<div class="grid five">{"".join(card(i["img"], i[lang]) for i in c["items"])}</div>' if c["items"] else ""
        more = f'<div class="more"><h4>{r("also")}</h4><div class="chips">{chips(c["more"])}</div></div>' if c["more"] else ""
        packs = f'<div class="packs">{packs}</div>' if packs else ""
        return f'<div class="group" data-group="{c["key"]}"><h3 class="sub">{e(c[lang])}</h3>{packs}{grid}{more}</div>'

    def channel(label, value, href):
        if value:
            return f'<a class="chan" href="{e(href)}" target="_blank" rel="noopener"><b>{label}</b><span>{e(value if label != "LinkedIn" else "E.L.G")}</span></a>'
        return f'<div class="chan off"><b>{label}</b><span>{r("pending")}</span></div>'

    wa = CONFIG["whatsapp"]
    channels = (channel("Email", CONFIG["email"], "mailto:" + CONFIG["email"])
                + channel("WhatsApp", "+" + wa if wa else "", "https://wa.me/" + wa)
                + channel("LinkedIn", CONFIG["linkedin"], CONFIG["linkedin"]))
    field = lambda n, k, ty="text", req="": f'<label>{r(k)}<input name="{n}" type="{ty}" {req}></label>'
    js = json.dumps({"email": CONFIG["email"], "endpoint": CONFIG["form_endpoint"],
                     **{k: T[k][lang] for k in ("sent", "mailopen", "nomail", "fail")}}, ensure_ascii=False)
    hreflang = "".join(f'<link rel="alternate" hreflang="{k}" href="{up}{p}index.html">' for k, (_, p) in LANGS.items())

    return f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{r("title")}</title>
<meta name="description" content="{r("desc")}">
{hreflang}
<link rel="stylesheet" href="{up}style.css">
</head>
<body>
<header>
  <a class="logo" href="#top"><img src="{O}2021/09/logo.png" alt="E.L.G"><span>E.L.G <small>TAIWAN</small></span></a>
  <nav><a href="#factory">{r("nav_factory")}</a><a href="#services">{r("nav_services")}</a><a href="#products">{r("nav_products")}</a><a href="#contact">{r("nav_contact")}</a></nav>
  <div class="langs">{langs}</div>
</header>
<main id="top">
<section class="hero">
  <div>
    <p class="eyebrow">{r("eyebrow")}</p>
    <h1>{r("h1")}</h1>
    <p class="lead">{r("lead")}</p>
    <p><a class="btn" href="#contact">{r("cta")}</a><a class="btn ghost" href="#products">{r("see")}</a></p>
  </div>
  <div class="slider">
    {"".join(f'<div class="slide{" on" if k == 0 else ""}"><div class="frame"><img src="{by[n]["img"]}" alt="{e(by[n][lang])}" style="transform:translateY({y}%) scale({z})"></div><p>{e(by[n][lang])}</p></div>' for k, (n, z, y) in enumerate(HERO))}
    <div class="dots">{"".join(f'<button type="button" aria-label="{i + 1}"></button>' for i in range(len(HERO)))}</div>
  </div>
</section>
<div class="stats">
  <div><b>2011</b><span>{r("s1")}</span></div><div><b>ISO 22716</b><span>{r("s2")}</span></div>
  <div><b>1,000</b><span>{r("s3")}</span></div><div><b>500</b><span>{r("s4")}</span></div>
</div>

<section id="factory">
  <h2>{r("f_h")}</h2><p class="intro">{r("f_p")}</p>
  <figure class="shot"><img src="{up}img/showroom.jpg" width="270" height="360" alt="{r("showroom")}" loading="lazy"><figcaption>{r("showroom")}</figcaption></figure>
  <h3 class="sub">{r("video_h")}</h3>
  <div class="video">
    <div class="screen"><iframe id="yt" src="https://www.youtube-nocookie.com/embed/{VIDEO_ID}?enablejsapi=1&playsinline=1&rel=0" title="{r("video_h")}" allow="autoplay; encrypted-media; picture-in-picture; fullscreen" allowfullscreen referrerpolicy="strict-origin-when-cross-origin"></iframe></div>
    <p id="cap" aria-live="polite">{e(CUES[0][3 if lang == "vi" else 2])}</p>
    <div class="subs"><button type="button" data-col="2" aria-pressed="{str(lang != "vi").lower()}">English</button><button type="button" data-col="3" aria-pressed="{str(lang == "vi").lower()}">Tiếng Việt</button></div>
    <p class="note">{r("video_note")}</p>
  </div>
  <h3 class="sub">{r("q_h")}</h3>
  <div class="grid three">{"".join(f'<div class="box"><h3>{e(q[lang][0])}</h3><p>{e(q[lang][1])}</p></div>' for q in QUALITY)}</div>
  <h3 class="sub">{r("cert_h")}</h3>
  <div class="cert">
    <a href="{up}img/iso22716.png" target="_blank" rel="noopener" title="{r("cert_view")}"><img src="{up}img/iso22716.png" alt="{r("cert_h")} THC24539-00" loading="lazy"></a>
    <dl><dt>{r("cert_no")}</dt><dd>THC24539-00</dd><dt>{r("cert_by")}</dt><dd>AFNOR ASIA</dd>
    <dt>{r("cert_scope_l")}</dt><dd>{r("cert_scope")}</dd><dt>{r("cert_site_l")}</dt><dd>{r("cert_site")}</dd>
    <dt>{r("cert_valid_l")}</dt><dd>2024-09-26 – 2027-09-25</dd></dl>
  </div>
</section>

<section id="services" class="tint">
  <h2>{r("svc_h")}</h2>
  <div class="grid five">{"".join(f'<figure class="cat"><img src="{O}2021/09/protucts-{c}.jpg" alt="" loading="lazy"><figcaption>{e(n[lang])}</figcaption></figure>' for c, n in CATS)}</div>
  <h2>{r("proc_h")}</h2>
  <ol class="steps">{"".join(f'<li><h3>{e(s[lang][0])}</h3><p>{e(s[lang][1])}</p></li>' for s in STEPS)}</ol>
  <h3 class="sub">{r("moq_h")}</h3>
  <table>{"".join(f'<tr><th>{e(a[lang])}</th><td>{e(b[lang])}</td></tr>' for a, b in MOQ)}</table>
  <p class="note">{r("moq_note")}</p>
</section>

<section id="products">
  <h2>{r("line_h")}</h2><p class="intro">{r("line_p")}</p>
  <div class="catalog">
  <aside class="tabs"><b>{r("cat_h")}</b><button type="button" data-cat="" aria-pressed="false">{r("all")}</button>{"".join(f'<button type="button" data-cat="{c["key"]}" aria-pressed="false">{e(c[lang])} <small>{c["total"]}</small></button>' for c in CATALOG)}</aside>
  <div class="list">{"".join(group(c) for c in CATALOG)}</div>
  </div>
  <h2>{r("her_h")}</h2><p class="intro">{r("her_p")}</p>
  <div class="grid four">{"".join(card(G + p + "/Goods_Pict.webp", n[lang]) for p, n in HERITAGE)}</div>
</section>

<section id="contact" class="dark">
  <div class="contact">
    <div>
      <h2>{r("c_h")}</h2><p>{r("c_p")}</p>
      {channels}
      <address><b>{r("company_name")}</b><br>{r("address")}<br>Tel <a href="tel:+88667266551">+886-6-726-6551</a><br>{r("hours")}</address>
    </div>
    <form id="inquiry">
      {field("name", "name", req="required")}{field("company", "company")}
      {field("email", "mail", "email", "required")}{field("country", "country", req="required")}
      <label>{r("type")}<select name="type">{"".join(f"<option>{e(x[lang])}</option>" for x in TYPES)}</select></label>
      {field("quantity", "qty")}
      <label class="wide">{r("ptype")}<input name="product" id="product"></label>
      <label class="wide">{r("msg")}<textarea name="message" rows="4" required></textarea></label>
      <button class="btn wide">{r("send")}</button>
      <p id="status" class="wide" role="status"></p>
    </form>
  </div>
</section>
</main>
<footer>© {r("company_name")}</footer>
<script>
const C={js};
document.querySelectorAll('[data-product]').forEach(a=>a.onclick=()=>{{document.getElementById('product').value=a.dataset.product}});
const tabs=[...document.querySelectorAll('.tabs button')];
const show=c=>{{tabs.forEach(b=>b.setAttribute('aria-pressed',b.dataset.cat===c));document.querySelectorAll('.group').forEach(g=>g.hidden=!!c&&g.dataset.group!==c)}};
tabs.forEach(b=>b.onclick=()=>{{show(b.dataset.cat);document.querySelector('.catalog').scrollIntoView()}});
show('');
const slides=[...document.querySelectorAll('.slide')],dots=[...document.querySelectorAll('.dots button')];
let at=0,timer;
const go=n=>{{at=n%slides.length;slides.forEach((x,i)=>x.classList.toggle('on',i===at));dots.forEach((x,i)=>x.classList.toggle('on',i===at))}};
const play=()=>{{clearInterval(timer);if(!matchMedia('(prefers-reduced-motion: reduce)').matches)timer=setInterval(()=>go(at+1),4500)}};
dots.forEach((x,i)=>x.onclick=()=>{{go(i);play()}});
go(0);play();
const cues={json.dumps(CUES, ensure_ascii=False)},cap=document.getElementById('cap'),subs=[...document.querySelectorAll('.subs button')];
let col={3 if lang == "vi" else 2},player,tick;
const draw=()=>{{const t=player&&player.getCurrentTime?player.getCurrentTime():0;const c=cues.find(q=>t>=q[0]&&t<q[1]);cap.textContent=c?c[col]:''}};
subs.forEach(b=>b.onclick=()=>{{col=+b.dataset.col;subs.forEach(x=>x.setAttribute('aria-pressed',x===b));draw()}});
window.onYouTubeIframeAPIReady=()=>{{player=new YT.Player('yt',{{host:'https://www.youtube-nocookie.com',events:{{onStateChange:ev=>{{clearInterval(tick);draw();if(ev.data===1)tick=setInterval(draw,200)}}}}}})}};
const api=document.createElement('script');api.src='https://www.youtube.com/iframe_api';document.head.appendChild(api);
const f=document.getElementById('inquiry'),s=document.getElementById('status');
f.onsubmit=async ev=>{{
  ev.preventDefault();
  const d=new FormData(f);
  if(C.endpoint){{
    try{{
      const res=await fetch(C.endpoint,{{method:'POST',body:d,headers:{{Accept:'application/json'}}}});
      if(!res.ok)throw 0;
      f.reset();s.textContent=C.sent;
    }}catch(_){{s.textContent=C.fail}}
  }}else if(C.email){{
    const body=[...d].map(([k,v])=>k+': '+v).join('\\n');
    location.href='mailto:'+C.email+'?subject='+encodeURIComponent('Inquiry - '+d.get('company')+' ('+d.get('country')+')')+'&body='+encodeURIComponent(body);
    s.textContent=C.mailopen;
  }}else s.textContent=C.nomail;
}};
</script>
</body>
</html>
'''


for lang, (_, path) in LANGS.items():
    out = ROOT / path / "index.html"
    out.parent.mkdir(exist_ok=True)
    out.write_text(page(lang), encoding="utf-8")
    print("built", out.relative_to(ROOT))
missing = [k for k in ("email", "whatsapp", "linkedin") if not CONFIG[k]]
if missing:
    print("尚未填寫：", ", ".join(missing))
