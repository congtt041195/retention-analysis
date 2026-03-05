---
marp: true
theme: analytics
size: 16:9
paginate: true
html: true
footer: "Game Events | Product Analytics | Th&aacute;ng 3, 2026"
---

<!-- _class: title -->

# T&#7841;i Sao Retention &#272;ang Gi&#7843;m?

**Ph&acirc;n t&iacute;ch nguy&ecirc;n nh&acirc;n suy gi&#7843;m retention tr&ecirc;n 618K l&#432;&#7907;t c&agrave;i &#273;&#7863;t**
Th&aacute;ng 3, 2026

<div class="accent-bar"></div>

<!--
Speaker Notes:
"Hom nay chung ta se trinh bay ket qua dieu tra ve su suy giam D1 va D7 retention trong 10 tuan qua. Chung ta da phan tich 618K luot cai dat tren tat ca quoc gia, kenh va phien ban ung dung. [ADVANCE]"
-->

---

<!-- _class: section-opener -->

## B&#7889;i C&#7843;nh

Chuy&#7879;n g&igrave; &#273;&atilde; x&#7843;y ra v&agrave; t&#7841;i sao ch&uacute;ng ta c&#7847;n &#273;i&#7873;u tra

<!--
Speaker Notes:
"Truoc khi di vao nguyen nhan goc re, hay xem cac chi so chinh. [ADVANCE]"
-->

---

<!-- _class: kpi -->

## Retention &#273;ang gi&#7843;m tr&ecirc;n to&agrave;n b&#7897; cohort

<div class="kpi-row">
  <div class="kpi-card">
    <div class="kpi-value negative">-5.0pp</div>
    <div class="kpi-label">D1 Retention</div>
    <div class="kpi-delta down">59.7% &rarr; 54.7%</div>
  </div>
  <div class="kpi-card">
    <div class="kpi-value negative">-5.3pp</div>
    <div class="kpi-label">D7 Retention</div>
    <div class="kpi-delta down">37.9% &rarr; 32.6%</div>
  </div>
  <div class="kpi-card">
    <div class="kpi-value">618K</div>
    <div class="kpi-label">T&#7893;ng l&#432;&#7907;t c&agrave;i &#273;&#7863;t</div>
    <div class="kpi-delta flat">28/07 &ndash; 06/10/2024</div>
  </div>
</div>

<div class="data-source">BigQuery: da_mock_test_dataset &middot; 28/07 &ndash; 29/10/2024 &middot; n=618K l&#432;&#7907;t c&agrave;i &#273;&#7863;t</div>

<!--
Speaker Notes:
"D1 retention giam 5 diem phan tram trong 10 cohort hang tuan. D7 cung giam tuong tu. Day la tren toan bo 618K luot cai dat. [PAUSE] Hay xem xu huong chi tiet. [ADVANCE]"
-->

---

<!-- _class: chart-full -->

## 10 cohort li&ecirc;n ti&#7871;p x&aacute;c nh&#7853;n xu h&#432;&#7899;ng gi&#7843;m

<div class="chart-container">
  <img src="charts/beat1_retention_trend.png" alt="Bi&#7875;u &#273;&#7891; D1 v&agrave; D7 retention gi&#7843;m qua 10 cohort h&agrave;ng tu&#7847;n">
  <div class="chart-source">Ngu&#7891;n: tbl_installs + tbl_sessions, cohort c&agrave;i &#273;&#7863;t h&agrave;ng tu&#7847;n 29/07 &ndash; 30/09/2024</div>
</div>

<!--
Speaker Notes:
"Moi diem la mot cohort cai dat hang tuan. Duong mau vang la D1 retention, duong xam la D7. Ca hai deu giam deu qua tung tuan. Day khong phai la bat thuong mot tuan — ma la xu huong keo dai. [ADVANCE]"
-->

---

<!-- _class: section-opener -->

## Ch&#7849;n &#272;o&aacute;n

Nguy&ecirc;n nh&acirc;n suy gi&#7843;m &#273;&#7871;n t&#7915; &#273;&acirc;u?

<!--
Speaker Notes:
"Gia thuyet dau tien cua chung toi la mot quoc gia hoac mot kenh mua lai xau keo trung binh xuong. Du lieu cho thay cau chuyen khac. [ADVANCE]"
-->

---

<!-- _class: takeaway -->

## &#272;&acirc;y kh&ocirc;ng ph&#7843;i l&agrave; v&#7845;n &#273;&#7873; c&#7911;a m&#7897;t ph&acirc;n kh&uacute;c duy nh&#7845;t

<div class="so-what">S&#7921; suy gi&#7843;m retention xu&#7845;t hi&#7879;n &#7903; m&#7885;i qu&#7889;c gia, m&#7885;i k&ecirc;nh mua l&#7841;i, v&agrave; m&#7885;i phi&ecirc;n b&#7843;n &#7913;ng d&#7909;ng. &#272;i&#7873;u n&agrave;y lo&#7841;i b&#7887; c&aacute;c gi&#7843; thuy&#7871;t &#273;&#417;n gi&#7843;n v&#7873; m&#7897;t nguy&ecirc;n nh&acirc;n duy nh&#7845;t.</div>

<div class="box-grid">
  <div class="box-card">
    <div class="card-title">T&#7845;t c&#7843; qu&#7889;c gia</div>
    <div class="card-desc">Top 10 qu&#7889;c gia &#273;&#7873;u gi&#7843;m 2.9-4.7pp</div>
  </div>
  <div class="box-card">
    <div class="card-title">T&#7845;t c&#7843; k&ecirc;nh</div>
    <div class="card-desc">Network A, B, Organic &#273;&#7873;u gi&#7843;m</div>
  </div>
  <div class="box-card">
    <div class="card-title">T&#7845;t c&#7843; phi&ecirc;n b&#7843;n</div>
    <div class="card-desc">v1.68 &#273;&#7871;n v1.93 &#273;&#7873;u c&oacute; xu h&#432;&#7899;ng gi&#7843;m</div>
  </div>
  <div class="box-card accent">
    <div class="card-title">Thi&#7871;t k&#7871; m&agrave;n ch&#417;i</div>
    <div class="card-desc">Ph&aacute;t hi&#7879;n &#273;&#7897; kh&oacute; t&#259;ng &#273;&#7897;t bi&#7871;n t&#7841;i Level 15</div>
  </div>
</div>

<!--
Speaker Notes:
"Chung toi da kiem tra 4 nhom gia thuyet. Quoc gia, kenh, va phien ban deu giam. Nhung chung toi tim thay dieu gi do cu the trong du lieu thiet ke man choi. [ADVANCE]"
-->

---

<!-- _class: chart-full -->

## M&#7885;i qu&#7889;c gia &#273;&#7873;u c&oacute; c&ugrave;ng xu h&#432;&#7899;ng

<div class="chart-container">
  <img src="charts/beat2_country_decline.png" alt="Bi&#7875;u &#273;&#7891; so s&aacute;nh D1 retention gi&#7843;m tr&ecirc;n t&#7845;t c&#7843; ph&acirc;n kh&uacute;c">
  <div class="chart-source">Ngu&#7891;n: tbl_installs + tbl_sessions, cohort s&#7899;m vs mu&#7897;n</div>
</div>

<!--
Speaker Notes:
"Bieu do nay cho thay retention cua cohort som (mau xam) so voi cohort muon (mau do). Moi phan khuc deu giam. UK va Mexico giam nhieu nhat, nhung khong phan khuc nao thoat. [ADVANCE]"
-->

---

<!-- _class: chart-full -->

## &#272;&#7897; kh&oacute; t&#259;ng &#273;&#7897;t bi&#7871;n t&#7841;i Level 15 &#273;ang ch&#7863;n ti&#7871;n tr&igrave;nh ng&#432;&#7901;i ch&#417;i

<div class="chart-container">
  <img src="charts/beat3_level15_failrate.png" alt="Bi&#7875;u &#273;&#7891; t&#7927; l&#7879; th&#7845;t b&#7841;i Level 15 t&#259;ng t&#7915; 47% l&ecirc;n 62%">
  <div class="chart-source">Ngu&#7891;n: tbl_level_status, phi&ecirc;n b&#7843;n c&#361; (1.68-1.76) vs phi&ecirc;n b&#7843;n m&#7899;i (1.85-1.93)</div>
</div>

<!--
Speaker Notes:
"Day la yeu to dong gop manh nhat ma chung toi tim thay. Ty le that bai o Level 15 tang gan 15 diem phan tram o cac phien ban moi. Cac level khac van on dinh hoac de hon. Dieu nay cho thay viec can bang lai do kho da qua tay o Level 15, tao ra mot buc tuong roi bo. [ADVANCE]"
-->

---

<!-- _class: takeaway -->

## Ng&#432;&#7901;i ch&#417;i g&#7863;p t&#432;&#7901;ng th&#7845;t b&#7841;i 62% c&oacute; kh&#7843; n&#259;ng r&#7901;i b&#7887; tr&#432;&#7899;c khi &#273;&#7871;n c&aacute;c c&#417; ch&#7871; ki&#7871;m ti&#7873;n

<div class="finding">
  <div class="finding-headline">Vi&#7879;c c&acirc;n b&#7857;ng l&#7841;i &#273;&#7897; kh&oacute; &#273;&atilde; qu&aacute; tay t&#7841;i Level 15</div>
  <div class="finding-detail">T&#7927; l&#7879; th&#7845;t b&#7841;i t&#259;ng t&#7915; 47% l&ecirc;n 62% (+14.6pp) &#7903; phi&ecirc;n b&#7843;n m&#7899;i trong khi h&#7847;u h&#7871;t c&aacute;c level kh&aacute;c gi&#7919; nguy&ecirc;n ho&#7863;c d&#7877; h&#417;n. Ng&#432;&#7901;i ch&#417;i kh&ocirc;ng v&#432;&#7907;t qua &#273;&#432;&#7907;c Level 15 s&#7869; kh&ocirc;ng bao gi&#7901; &#273;&#7871;n &#273;&#432;&#7907;c c&aacute;c c&#417; ch&#7871; monetization &#273;&#7849;y LTV.</div>
  <div class="finding-impact">62% t&#7927; l&#7879; th&#7845;t b&#7841;i &middot; +14.6pp t&#259;ng &middot; &#7842;nh h&#432;&#7903;ng t&#7845;t c&#7843; l&#432;&#7907;t c&agrave;i m&#7899;i tr&ecirc;n v1.85+</div>
</div>

<!--
Speaker Notes:
"Ty le that bai 62% co nghia la gan hai phan ba so lan thu o Level 15 deu that bai. Nguoi choi khong the tien len se roi bo. Va dieu quan trong la cac level sau 15 moi co cac co che kiem tien — de nghi IAP, video thuong. Nhung nguoi choi nay khong bao gio nhin thay chung. [ADVANCE]"
-->

---

<!-- _class: chart-full -->

## L&#432;&#7907;ng c&agrave;i &#273;&#7863;t gi&#7843;m 70% t&#7915; &#273;&#7881;nh, thay &#273;&#7893;i c&#417; c&#7845;u ng&#432;&#7901;i ch&#417;i

<div class="chart-container">
  <img src="charts/beat4_install_volume.png" alt="Bi&#7875;u &#273;&#7891; l&#432;&#7907;ng c&agrave;i &#273;&#7863;t h&agrave;ng ng&agrave;y gi&#7843;m t&#7915; 14K xu&#7889;ng d&#432;&#7899;i 4K">
  <div class="chart-source">Ngu&#7891;n: tbl_installs, h&agrave;ng ng&agrave;y 01/08 &ndash; 15/10/2024</div>
</div>

<!--
Speaker Notes:
"Co mot yeu to cong huong. Luong cai dat giam tu 14.000 mot ngay vao thang 8 xuong duoi 4.000 vao thang 10. Dieu nay co the do thay doi ngan sach UA. Khi luong cai dat tra phi giam, ty le organic tang len — va nguoi dung organic co retention thap hon 12 diem phan tram so voi nguoi dung tra phi. Su thay doi co cau nay lam tram trong them van de thiet ke game. [ADVANCE]"
-->

---

<!-- _class: impact -->

## Hai l&#7921;c l&#432;&#7907;ng &#273;ang c&#7897;ng h&#432;&#7903;ng: gameplay kh&oacute; h&#417;n + &iacute;t l&#432;&#7907;t c&agrave;i ch&#7845;t l&#432;&#7907;ng cao h&#417;n

<!--
Speaker Notes:
"[PAUSE] Vay chung ta co hai luc luong dang tac dong cung luc. Van de thiet ke game voi Level 15 day nguoi choi ra, trong khi luong UA giam lam thay doi co cau nguoi dung sang nhom co retention thap hon. Hay xem chung ta co the lam gi. [ADVANCE]"
-->

---

<!-- _class: chart-full -->

## S&#7917;a Level 15 l&agrave; &#273;&ograve;n b&#7849;y c&oacute; &#273;&#7897; tin c&#7853;y cao nh&#7845;t

<div class="chart-container">
  <img src="charts/beat6_opportunity_sizing.png" alt="Bi&#7875;u &#273;&#7891; &#273;&#7883;nh l&#432;&#7907;ng c&#417; h&#7897;i t&#7915; $200K &#273;&#7871;n $2.6M">
  <div class="chart-source">D&#7921;a tr&ecirc;n ARPDAU $0.07 v&agrave; l&#432;&#7907;ng c&agrave;i &#273;&#7863;t h&agrave;ng tu&#7847;n 38K</div>
</div>

<!--
Speaker Notes:
"Chung toi da dinh luong ba kich ban. Truong hop than trong — chi sua do kho Level 15 — phuc hoi khoang 200 ngan do la doanh thu hang nam. Ket hop voi toi uu UA va sua loi v1.93, truong hop co so dat 339 ngan. Va neu luong cai dat cung phuc hoi, tiem nang la 2.6 trieu. [ADVANCE]"
-->

---

<!-- _class: recommendation -->

## Ba h&agrave;nh &#273;&#7897;ng theo th&#7913; t&#7921; &#273;&#7897; tin c&#7853;y

<div class="rec-row">
  <div class="rec-number">1</div>
  <div class="rec-content">
    <div class="rec-action">C&acirc;n b&#7857;ng l&#7841;i &#273;&#7897; kh&oacute; Level 15</div>
    <div class="rec-rationale">Gi&#7843;m t&#7927; l&#7879; th&#7845;t b&#7841;i t&#7915; 62% xu&#7889;ng ~45%. D&#7921; ki&#7871;n t&#259;ng 2-3pp D1, ph&#7909;c h&#7891;i ~$200K/n&#259;m. N&#7895; l&#7921;c 1-2 sprint.</div>
  </div>
  <div class="rec-confidence high">CAO</div>
</div>

<div class="rec-row">
  <div class="rec-number">2</div>
  <div class="rec-content">
    <div class="rec-action">&#272;i&#7873;u tra s&#7921; s&#7909;t gi&#7843;m retention c&#7911;a v1.93</div>
    <div class="rec-rationale">v1.93 D1 gi&#7843;m xu&#7889;ng 46.1% (so v&#7899;i 54.5% c&#7911;a v1.91). Cohort nh&#7887; nh&#432;ng gi&#7843;m m&#7841;nh, c&oacute; th&#7875; l&agrave; bug ho&#7863;c thay &#273;&#7893;i UI.</div>
  </div>
  <div class="rec-confidence medium">TRUNG B&Igrave;NH</div>
</div>

<div class="rec-row">
  <div class="rec-number">3</div>
  <div class="rec-content">
    <div class="rec-action">&#272;&aacute;nh gi&aacute; l&#7841;i ph&acirc;n b&#7893; k&ecirc;nh UA</div>
    <div class="rec-rationale">L&#432;&#7907;ng c&agrave;i &#273;&#7863;t gi&#7843;m 70%. N&#7871;u c&oacute; ch&#7911; &#273;&iacute;ch, &#273;&#7843;m b&#7843;o ng&acirc;n s&aacute;ch c&ograve;n l&#7841;i nh&#7855;m v&agrave;o ph&acirc;n kh&uacute;c c&oacute; retention cao nh&#7845;t.</div>
  </div>
  <div class="rec-confidence low">TH&#7844;P</div>
</div>

<!--
Speaker Notes:
"Ba khuyen nghi, sap xep theo do tin cay. Thu nhat: can bang lai Level 15. Day la do tin cay cao vi du lieu ro rang cho thay ty le that bai tang dot bien o phien ban moi. Thu hai: dieu tra v1.93 cu the — co the co bug. Thu ba: xem lai chien luoc UA khi luong cai dat thay doi. [ADVANCE]"
-->

---

<!-- _class: insight -->

## L&#7897; tr&igrave;nh &#273;&#7873; xu&#7845;t

<div class="timeline">
  <div class="timeline-stop active">
    <div class="dot"></div>
    <div class="stop-title">Tu&#7847;n 1</div>
    <div class="stop-desc">C&acirc;n b&#7857;ng Level 15<br>+ Ki&#7875;m tra v1.93</div>
  </div>
  <div class="timeline-stop">
    <div class="dot"></div>
    <div class="stop-title">Tu&#7847;n 2</div>
    <div class="stop-desc">Tri&#7875;n khai b&#7843;n s&#7917;a<br>+ &#272;&aacute;nh gi&aacute; UA</div>
  </div>
  <div class="timeline-stop">
    <div class="dot"></div>
    <div class="stop-title">Tu&#7847;n 4</div>
    <div class="stop-desc">&#272;o l&#432;&#7901;ng D1/D7<br>tr&ecirc;n cohort m&#7899;i</div>
  </div>
</div>

<div class="so-what">Ch&#7881; s&#7889; th&agrave;nh c&ocirc;ng: D1 retention ph&#7909;c h&#7891;i tr&ecirc;n 57% trong v&ograve;ng 4 tu&#7847;n sau khi tri&#7875;n khai b&#7843;n s&#7917;a Level 15.</div>

<!--
Speaker Notes:
"Day la lo trinh. Tuan 1: sua Level 15 va kiem tra v1.93. Tuan 2: trien khai va danh gia UA. Tuan 4: do luong tac dong tren cohort moi. Chi so thanh cong la D1 retention tren 57%. [ADVANCE]"
-->

---

<!-- _class: appendix -->

## Ph&#7909; l&#7909;c: Ph&#432;&#417;ng ph&aacute;p & Ghi ch&uacute; d&#7919; li&#7879;u

- **Ngu&#7891;n d&#7919; li&#7879;u:** BigQuery `bi-recruitment-452004.da_mock_test_dataset`, 6 b&#7843;ng
- **Giai &#273;o&#7841;n ph&acirc;n t&iacute;ch:** Cohort c&agrave;i &#273;&#7863;t 28/07 &ndash; 06/10/2024; sessions &#273;&#7871;n 29/10
- **&#272;i&#7875;m x&aacute;c th&#7921;c:** B (78/100) &mdash; t&#7845;t c&#7843; ph&aacute;t hi&#7879;n &#273;&#432;&#7907;c x&aacute;c nh&#7853;n v&#7873; h&#432;&#7899;ng; &#273;&#7897; nh&#7841;y c&#7843;m nh&#7887; v&#7873; t&#7927; l&#7879; ch&iacute;nh x&aacute;c
- **L&#432;u &yacute;:** D&#7919; li&#7879;u ng&agrave;y t&#432;&#417;ng lai (2041) &#273;&atilde; l&#7885;c; enum d&ugrave;ng ch&#7919; th&#432;&#7901;ng v&#7899;i g&#7841;ch d&#432;&#7899;i (`_win`, `_lose`); 61 b&#7843;n ghi tr&ugrave;ng (kh&ocirc;ng &#273;&aacute;ng k&#7875;)
- **V&#7873; &#273;&#7897; tin c&#7853;y:** Ph&aacute;t hi&#7879;n Level 15 l&agrave; t&#432;&#417;ng quan, ch&#432;a ch&#7913;ng minh nh&acirc;n qu&#7843;. S&#7921; suy gi&#7843;m l&#432;&#7907;ng c&agrave;i &#273;&#7863;t c&oacute; th&#7875; c&oacute; nguy&ecirc;n nh&acirc;n &#273;&#7897;c l&#7853;p.

<div class="data-source">Ph&acirc;n t&iacute;ch &#273;&#432;&#7907;c x&aacute;c th&#7921;c &#273;&#7897;c l&#7853;p qua BigQuery &middot; Th&aacute;ng 3, 2026</div>

<!--
Speaker Notes:
"Slide nay noi ve phuong phap. Diem chinh: tat ca phat hien deu duoc xac thuc doc lap qua BigQuery. Diem xac thuc la B — dung huong voi do nhay cam nho ve con so chinh xac. [END]"
-->
