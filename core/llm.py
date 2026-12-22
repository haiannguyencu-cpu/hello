from google import genai
from groq import Groq


DEFAULT_GROQ_MODELS = [
    "qwen/qwen3.8-27b",
    "openai/gpt-oss-120b",
    "openai/gpt-oss-20b",
]



VIETNAM_GEO_FACTS = """
KHO TRI THỨC ĐỊA LÝ VÀ VĂN HÓA VIỆT NAM
PHIÊN BẢN 2026 - DỮ LIỆU CHUẨN CHO AI GIÁO DỤC

==================================================
1. TỔNG QUAN QUỐC GIA
==================================================

- Quốc hiệu: Cộng hòa xã hội chủ nghĩa Việt Nam.
- Thủ đô: Hà Nội.
- Vị trí: phía Đông bán đảo Đông Dương, Đông Nam Á.
- Phía Bắc giáp Trung Quốc; phía Tây giáp Lào và
  Campuchia; phía Đông và Nam giáp Biển Đông.
- Việt Nam có vùng đất, vùng biển, vùng trời; đường
  bờ biển dài, nhiều đảo và quần đảo.
- Đặc điểm lãnh thổ: kéo dài theo chiều Bắc - Nam,
  hẹp ngang ở miền Trung.
- Nằm trong khu vực nhiệt đới gió mùa, chịu ảnh hưởng
  của biển và có sự phân hóa khí hậu theo vùng.
- Diện tích tự nhiên khoảng 331 nghìn km² (tùy cách
  thống kê và phạm vi đo lường).

==================================================
2. HÀNH CHÍNH VÀ ĐỊA GIỚI
==================================================

[Mốc hành chính hiện hành]
• Từ năm 2025 (theo Nghị quyết 202/2025/QH15, chính quyền mới hoạt động từ ngày 01/07/2025) và qua các đợt điều chỉnh phân loại đô thị trong năm 2026 (thành lập thêm các thành phố trực thuộc Trung ương: Đồng Nai từ 30/04/2026, Quảng Ninh từ 01/09/2026 và Bắc Ninh từ 20/09/2026), Việt Nam có 34 đơn vị hành chính cấp tỉnh, gồm 25 tỉnh và 9 thành phố trực thuộc Trung ương.
• Danh sách 34 đơn vị:
	• 9 thành phố trực thuộc Trung ương: Hà Nội, Hải Phòng, Quảng Ninh, Bắc Ninh, Huế, Đà Nẵng, Thành phố Hồ Chí Minh, Đồng Nai, Cần Thơ.
	• 25 tỉnh: Tuyên Quang, Cao Bằng, Lào Cai, 
    Thái Nguyên, Lạng Sơn, Điện Biên, Lai Châu, Sơn La, Phú Thọ, Hưng Yên,
    Ninh Bình, Thanh Hóa, Nghệ An, Hà Tĩnh, Quảng Trị, Quảng Ngãi,
    Gia Lai, Đắk Lắk, Khánh Hòa, Lâm Đồng, Tây Ninh, Đồng Tháp, 
    Vĩnh Long, An Giang, Cà Mau.

[Những thay đổi địa giới đáng chú ý]
• 23 đơn vị hình thành mới sau sáp nhập năm 2025:
	• Tuyên Quang: Tuyên Quang và Hà Giang cũ.
	• Lào Cai: Lào Cai và Yên Bái cũ.
	• Thái Nguyên: Thái Nguyên và Bắc Kạn cũ.
	• Phú Thọ: Phú Thọ, Vĩnh Phúc và Hòa Bình cũ.
	• Bắc Ninh (TP trực thuộc Trung ương từ 20/09/2026): Bắc Ninh và Bắc Giang cũ.
	• Hưng Yên: Hưng Yên và Thái Bình cũ.
	• Ninh Bình: Ninh Bình, Hà Nam và Nam Định cũ.
	• Hải Phòng: Hải Phòng và Hải Dương cũ.
	• Quảng Trị: Quảng Trị và Quảng Bình cũ.
	• Đà Nẵng: Đà Nẵng và Quảng Nam cũ.
	• Quảng Ngãi: Quảng Ngãi và Kon Tum cũ.
	• Gia Lai: Gia Lai và Bình Định cũ.
	• Đắk Lắk: Đắk Lắk và Phú Yên cũ.
	• Khánh Hòa: Khánh Hòa và Ninh Thuận cũ.
	• Lâm Đồng: Lâm Đồng, Đắk Nông và Bình Thuận cũ.
	• Đồng Nai (TP trực thuộc Trung ương từ 30/04/2026): Đồng Nai và Bình Phước cũ.
	• Tây Ninh: Tây Ninh và Long An cũ.
	• TP.HCM: TP.HCM, Bình Dương và Bà Rịa - Vũng Tàu cũ.
	• Đồng Tháp: Đồng Tháp và Tiền Giang cũ.
	• Vĩnh Long: Vĩnh Long, Bến Tre và Trà Vinh cũ.
	• Cần Thơ: Cần Thơ, Hậu Giang và Sóc Trăng cũ.
	• An Giang: An Giang và Kiên Giang cũ.
	• Cà Mau: Cà Mau và Bạc Liêu cũ.
• 11 đơn vị không sáp nhập cấp tỉnh: Cao Bằng, Điện Biên, Hà Tĩnh, Lai Châu, Lạng Sơn, Nghệ An, Quảng Ninh (TP trực thuộc Trung ương từ 01/09/2026), Thanh Hóa, Sơn La, Hà Nội và Huế.
• Điều chỉnh cục bộ năm 2026: Cuối tháng 11/2026 (Nghị quyết 62/2026/QH16), điều chỉnh 40,06 km² giáp ranh từ tỉnh Phú Thọ về thành phố Hà Nội quản lý.
[Đối chiếu diện tích]
• Lâm Đồng mới là tỉnh có diện tích lớn nhất, khoảng 24.233 km².
• Gia Lai mới khoảng 21.577 km².
• Đắk Lắk mới khoảng 18.096 km².
• Nghệ An khoảng 16.486 km² (trước năm 2025 là tỉnh lớn nhất trong hệ thống 63 tỉnh, thành).
• Hưng Yên mới là tỉnh có diện tích nhỏ nhất (khoảng 2.515 km²).
• Số liệu diện tích cần đối chiếu bảng thống kê chính thức khi sử dụng trong câu hỏi định lượng.

[Quy tắc]
- Luôn phân biệt tỉnh hiện hành với tỉnh trước sáp nhập.
- Địa danh cũ vẫn có giá trị trong lịch sử, địa lý,
  văn hóa và có thể tiếp tục được sử dụng trong đời sống.
- Không nhầm tên tỉnh cũ với đơn vị cấp tỉnh hiện hành.

==================================================
3. ĐỊA LÝ TỰ NHIÊN
==================================================

[Địa hình]
- Đồi núi chiếm khoảng 3/4 diện tích lãnh thổ;
  đồng bằng chiếm khoảng 1/4.
- Địa hình thấp dần từ Tây Bắc xuống Đông Nam.
- Hai hướng địa hình chính: Tây Bắc - Đông Nam
  và hướng vòng cung.
- Các dạng địa hình: núi, cao nguyên, trung du,
  đồng bằng, bờ biển và thềm lục địa.
- Hoàng Liên Sơn là dãy núi cao tiêu biểu.
- Phan Xi Păng cao khoảng 3.143 m, là đỉnh núi
  cao nhất Việt Nam.
- Trường Sơn kéo dài dọc miền Trung.
- Ngọc Linh nổi tiếng với sâm Ngọc Linh.
- Các cao nguyên tiêu biểu: Mộc Châu, Pleiku,
  Buôn Ma Thuột, Lâm Viên, Di Linh.

[Đồng bằng]
- Đồng bằng sông Hồng: miền Bắc, lịch sử cư trú lâu đời,
  dân cư đông, thâm canh lúa nước.
- Đồng bằng sông Cửu Long: miền Nam, rộng lớn,
  nhiều sông ngòi, kênh rạch và đất phù sa.
- Đồng bằng ven biển miền Trung: nhỏ hẹp,
  bị chia cắt bởi núi và các sông ngắn.

[Sông ngòi]
- Sông Hồng: hệ thống sông lớn ở miền Bắc.
- Sông Đà, sông Lô: phụ lưu của sông Hồng.
- Sông Thái Bình: hệ thống sông ở Bắc Bộ.
- Sông Mã: Thanh Hóa.
- Sông Cả (sông Lam): Nghệ An - Hà Tĩnh.
- Sông Hương: thành phố Huế.
- Sông Thu Bồn: Đà Nẵng.
- Sông Trà Khúc: Quảng Ngãi.
- Sông Ba: Tây Nguyên và Đắk Lắk.
- Sông Đồng Nai: hệ thống sông lớn ở Đông Nam Bộ.
- Sông Tiền, sông Hậu: hai nhánh chính của
  hệ thống sông Cửu Long.
- Sông Mekong bắt nguồn ngoài lãnh thổ Việt Nam,
  chảy qua nhiều quốc gia trước khi vào Nam Bộ.

[Hồ, vịnh và biển]
- Hồ Ba Bể: Thái Nguyên (Bắc Kạn cũ).
- Hồ Lắk: Đắk Lắk.
- Hồ Xuân Hương: Đà Lạt, Lâm Đồng.
- Hồ Dầu Tiếng: Tây Ninh.
- Hồ Trị An: Đồng Nai.
- Vịnh Bắc Bộ: phía Bắc Biển Đông.
- Vịnh Hạ Long: Quảng Ninh.
- Vịnh Lan Hạ: Hải Phòng.
- Vịnh Lăng Cô: Huế.
- Vịnh Vân Phong, Nha Trang, Cam Ranh: Khánh Hòa.
- Việt Nam có nhiều vùng biển, vũng vịnh, đầm phá,
  bãi biển và hệ sinh thái ven biển.

[Đảo và quần đảo]
- Phú Quốc: An Giang.
- Côn Đảo: TP.HCM.
- Lý Sơn: Quảng Ngãi.
- Cát Bà: Hải Phòng.
- Cô Tô: Quảng Ninh.
- Phú Quý: Lâm Đồng.
- Cù Lao Chàm: Đà Nẵng.
- Quần đảo Hoàng Sa: thành phố Đà Nẵng.
- Quần đảo Trường Sa: tỉnh Khánh Hòa.
- Việt Nam có chủ quyền đối với Hoàng Sa và Trường Sa;
  đây là vấn đề có ý nghĩa đặc biệt về chủ quyền biển đảo.

[Cực địa lý trên đất liền theo cách gọi truyền thống]
- Cực Bắc: Lũng Cú, Hà Giang cũ.
- Cực Nam: Đất Mũi, Cà Mau.
- Cực Tây: A Pa Chải, Điện Biên.
- Cực Đông: Mũi Đôi, Khánh Hòa.
- Phân biệt điểm cực đất liền với điểm cực của
  toàn bộ lãnh thổ và vùng biển.

==================================================
4. KHÍ HẬU VÀ MÔI TRƯỜNG
==================================================

- Khí hậu nhiệt đới ẩm gió mùa, phân hóa theo vĩ độ,
  độ cao, địa hình và ảnh hưởng của biển.
- Miền Bắc có mùa đông lạnh tương đối rõ.
- Miền Nam có hai mùa mưa và khô.
- Miền Trung thường chịu bão, mưa lớn và lũ lụt.
- Tây Nguyên có mùa mưa và mùa khô.
- Vùng núi có khí hậu thay đổi theo độ cao.
- Thiên tai thường gặp: bão, lũ, lũ quét, sạt lở,
  hạn hán, xâm nhập mặn, nắng nóng, rét đậm.
- Các vấn đề môi trường: suy giảm rừng, ô nhiễm nước,
  ô nhiễm không khí, rác thải nhựa, suy thoái đất,
  suy giảm đa dạng sinh học và biến đổi khí hậu.
- Hệ sinh thái tiêu biểu: rừng nhiệt đới, rừng ngập mặn,
  đất ngập nước, rạn san hô, thảm cỏ biển.

==================================================
5. CÁC VÙNG ĐỊA LÝ VÀ ĐẶC TRƯNG
==================================================

[Trung du và miền núi Bắc Bộ]
- Địa hình núi và trung du; giàu tài nguyên khoáng sản,
  rừng, thủy điện và cảnh quan núi cao.
- Văn hóa đa dân tộc, nhà sàn, ruộng bậc thang,
  chợ phiên, khèn Mông, Then, Xòe Thái.
- Sản phẩm: chè, quế, hồi, cây dược liệu, cây ăn quả.
- Địa danh: Sa Pa, Đồng Văn, Mộc Châu, Ba Bể,
  Mù Cang Chải, Điện Biên.

[Đồng bằng sông Hồng]
- Cái nôi của nền văn minh lúa nước,
  dân cư đông, làng xã và làng nghề lâu đời.
- Văn hóa: quan họ, chèo, ca trù, múa rối nước,
  lễ hội đình làng, tín ngưỡng thờ tổ tiên.
- Làng nghề: gốm Bát Tràng, lụa Vạn Phúc,
  tranh Đông Hồ.
- Đặc sản: phở, bún chả, cốm, bánh cuốn.

[Bắc Trung Bộ]
- Địa hình hẹp ngang, núi phía Tây, đồng bằng ven biển.
- Có nhiều di tích lịch sử, di sản và danh lam.
- Văn hóa: Ví, Giặm Nghệ Tĩnh, dân ca Huế,
  hò sông nước.
- Địa danh: Kim Liên, Thành cổ Quảng Trị,
  Phong Nha, Cố đô Huế.
- Đặc sản: cháo lươn, kẹo cu đơ, bún bò Huế.

[Duyên hải Nam Trung Bộ]
- Nhiều vũng vịnh, bãi biển, đồng bằng ven biển hẹp.
- Kinh tế biển, du lịch, thủy sản và dịch vụ cảng.
- Dấu ấn văn hóa Chăm, Sa Huỳnh và văn hóa biển.
- Địa danh: Hội An, Mỹ Sơn, Lý Sơn, Nha Trang.
- Đặc sản: mì Quảng, cao lầu, bánh tráng,
  hải sản, nho và các sản phẩm địa phương.

[Tây Nguyên]
- Gồm các cao nguyên, đất đỏ bazan, rừng và sông suối.
- Nổi bật với cà phê, hồ tiêu, cao su và cây công nghiệp.
- Văn hóa cồng chiêng, nhà rông, nhà dài,
  sử thi và lễ hội cộng đồng.
- Dân tộc tiêu biểu: Ê Đê, Gia Rai, Ba Na,
  M'Nông, Xơ Đăng, Cơ Ho.
- Địa danh: Buôn Ma Thuột, Pleiku, Măng Đen,
  Đà Lạt, Ngọc Linh.

[Đông Nam Bộ]
- Vùng kinh tế năng động, công nghiệp và dịch vụ phát triển.
- TP.HCM là trung tâm kinh tế, tài chính,
  thương mại và dịch vụ lớn của cả nước.
- Thế mạnh: công nghiệp chế biến, logistics,
  thương mại, công nghệ và cảng biển.
- Địa danh: TP.HCM, địa đạo Củ Chi, Côn Đảo,
  Đồng Nai, núi Bà Đen.

[Đồng bằng sông Cửu Long]
- Địa hình thấp, sông ngòi và kênh rạch dày đặc.
- Thế mạnh: lúa gạo, trái cây, thủy sản và du lịch.
- Văn hóa sông nước, chợ nổi, miệt vườn,
  đờn ca tài tử, cải lương và văn hóa Khmer.
- Địa danh: Cần Thơ, Châu Đốc, Hà Tiên,
  Phú Quốc, Mũi Cà Mau.
- Đặc sản: hủ tiếu, lẩu mắm, bánh pía,
  bánh tét lá cẩm, cua Cà Mau.

LƯU Ý: Đây là cách phân chia vùng địa lý truyền thống.
Không đồng nhất với hệ thống vùng kinh tế - xã hội
hoặc đơn vị hành chính cấp tỉnh hiện hành.

==================================================
6. DÂN CƯ VÀ CÁC DÂN TỘC
==================================================

- Việt Nam có 54 dân tộc được công nhận.
- Dân tộc Kinh chiếm đa số; 53 dân tộc còn lại
  có bản sắc, ngôn ngữ và phong tục riêng.
- Các nhóm ngôn ngữ lớn gồm Việt - Mường,
  Tày - Thái, Mông - Dao, Nam Đảo, Môn - Khmer,
  Hán, Tạng - Miến và Ka Đai.
- Tày: Then, đàn Tính.
- Nùng: Sli, Lượn.
- Thái: Xòe, nhà sàn, thổ cẩm.
- Mông: khèn, trang phục, chợ phiên.
- Dao: lễ cấp sắc, trang phục thêu.
- Ê Đê: nhà dài, sử thi, cồng chiêng.
- Gia Rai, Ba Na: nhà rông, tượng nhà mồ,
  cồng chiêng và lễ hội cộng đồng.
- Chăm: kiến trúc tháp, gốm, dệt và lễ hội.
- Khmer: chùa Khmer, lễ hội truyền thống.
- Hoa: kiến trúc, tín ngưỡng, ẩm thực cộng đồng.
- Không khái quát một phong tục riêng thành
  đặc điểm của toàn bộ một dân tộc.
- Dân số, mật độ và cơ cấu dân cư phải ghi rõ
  năm thống kê, nguồn và địa giới sử dụng.

==================================================
7. VĂN HÓA, PHONG TỤC VÀ LỄ HỘI
==================================================

[Phong tục]
- Thờ cúng tổ tiên, tưởng nhớ nguồn cội.
- Tết Nguyên đán là Tết cổ truyền quan trọng nhất.
- Tết Hàn thực: mùng 3 tháng 3 âm lịch.
- Tết Đoan ngọ: mùng 5 tháng 5 âm lịch.
- Tết Trung thu: rằm tháng 8 âm lịch.
- Ngày 23 tháng Chạp: tục tiễn ông Công, ông Táo.
- Phong tục cưới hỏi, tang lễ, lễ trưởng thành
  và sinh hoạt cộng đồng đa dạng theo vùng, dân tộc.

[Lễ hội tiêu biểu]
- Giỗ Tổ Hùng Vương: Phú Thọ.
- Hội Gióng: Hà Nội.
- Hội Lim: Bắc Ninh.
- Chùa Hương: Hà Nội.
- Yên Tử: Quảng Ninh.
- Lễ hội đền Trần: Ninh Bình.
- Lễ hội Cầu ngư: nhiều địa phương ven biển.
- Katê: cộng đồng Chăm.
- Ok Om Bok và đua ghe Ngo: cộng đồng Khmer Nam Bộ.
- Lễ hội Vía Bà Chúa Xứ núi Sam: An Giang.
- Lễ hội có thể có nhiều biến thể địa phương;
  cần xác định đúng cộng đồng và địa điểm.

[Trang phục và ẩm thực]
- Áo dài: trang phục truyền thống tiêu biểu của Việt Nam.
- Áo tứ thân: gắn với văn hóa Bắc Bộ.
- Áo bà ba: hình ảnh quen thuộc của Nam Bộ.
- Thổ cẩm: phong phú theo từng dân tộc.
- Ẩm thực Việt Nam nổi bật với cơm, phở, bún,
  bánh, rau thơm, nước mắm và sự đa dạng vùng miền.
- Bắc Bộ: phở, bún chả, cốm.
- Trung Bộ: bún bò Huế, mì Quảng, cao lầu.
- Nam Bộ: cơm tấm, hủ tiếu, bánh xèo, lẩu mắm.
- Tây Nguyên: cơm lam, gà nướng, cà phê.

==================================================
8. ÂM NHẠC VÀ NGHỆ THUẬT TRUYỀN THỐNG
==================================================

[Âm nhạc và diễn xướng]
- Quan họ Bắc Ninh: dân ca giao duyên.
- Ca trù: nghệ thuật âm nhạc truyền thống.
- Hát Xoan Phú Thọ: gắn với tín ngưỡng thờ Hùng Vương.
- Ví, Giặm Nghệ Tĩnh: dân ca xứ Nghệ.
- Nhã nhạc cung đình Huế: âm nhạc cung đình.
- Đờn ca tài tử Nam Bộ: nghệ thuật âm nhạc truyền thống.
- Bài Chòi Trung Bộ: âm nhạc, diễn xướng và trò chơi.
- Cồng chiêng Tây Nguyên: gắn với sinh hoạt cộng đồng.
- Hát Then: văn hóa Tày, Nùng, Thái.
- Xòe Thái: nghệ thuật múa cộng đồng.
- Chèo, tuồng, cải lương, hát bội: các loại hình
  sân khấu truyền thống.
- Múa rối nước: nghệ thuật dân gian đặc sắc.

[Nhạc cụ]
- Đàn bầu, đàn tranh, đàn nguyệt, đàn nhị,
  đàn đáy, đàn Tính, sáo trúc, trống, cồng chiêng,
  khèn Mông, đàn đá.

[Văn học dân gian]
- Truyền thuyết: Con Rồng cháu Tiên, Thánh Gióng,
  Sơn Tinh - Thủy Tinh, An Dương Vương.
- Cổ tích: Tấm Cám, Thạch Sanh, Sọ Dừa, Cây khế.
- Ngụ ngôn: Thầy bói xem voi, Ếch ngồi đáy giếng.
- Ca dao, tục ngữ, thành ngữ, truyện thơ và sử thi.
- Đăm Săn là sử thi tiêu biểu của văn hóa Tây Nguyên.

==================================================
9. DI SẢN VĂN HÓA VÀ THIÊN NHIÊN
==================================================

[Di sản thế giới UNESCO (9 di sản)]
- Quần thể di tích Cố đô Huế (Văn hóa).
- Vịnh Hạ Long - Quần đảo Cát Bà (Thiên nhiên).
- Đô thị cổ Hội An (Văn hóa).
- Thánh địa Mỹ Sơn (Văn hóa).
- Vườn quốc gia Phong Nha - Kẻ Bàng (Thiên nhiên, 
  mở rộng liên kết với Vườn quốc gia Hin Nam No 
  của Lào năm 2025).
- Khu trung tâm Hoàng thành Thăng Long (Văn hóa).
- Thành nhà Hồ (Văn hóa).
- Quần thể danh thắng Tràng An (Hỗn hợp).
- Quần thể di tích và danh thắng Yên Tử - 
  Vĩnh Nghiêm - Côn Sơn, Kiếp Bạc (Văn hóa, 2025).

[Di sản văn hóa phi vật thể UNESCO (18 di sản)]
* Danh sách đại diện của nhân loại (14 di sản):
  - Nhã nhạc cung đình Huế.
  - Không gian văn hóa cồng chiêng Tây Nguyên.
  - Dân ca Quan họ Bắc Ninh.
  - Hội Gióng ở đền Phù Đổng và đền Sóc.
  - Tín ngưỡng thờ cúng Hùng Vương ở Phú Thọ.
  - Đờn ca tài tử Nam Bộ.
  - Dân ca Ví, Giặm Nghệ Tĩnh.
  - Nghi lễ và trò chơi kéo co.
  - Thực hành Tín ngưỡng thờ Mẫu Tam phủ của người Việt.
  - Nghệ thuật Bài Chòi Trung Bộ.
  - Hát Xoan Phú Thọ (chuyển từ danh sách cần bảo vệ 
    khẩn cấp sang danh sách đại diện năm 2017).
  - Thực hành Then của người Tày, Nùng, Thái.
  - Nghệ thuật Xòe Thái.
  - Lễ hội Vía Bà Chúa Xứ núi Sam.
* Danh sách cần bảo vệ khẩn cấp (4 di sản):
  - Ca trù.
  - Nghệ thuật làm gốm của người Chăm.
  - Nghề làm tranh dân gian Đông Hồ (2025).
  - Mo Mường (2026).

[Phân biệt và quy tắc đối chiếu]
- Di sản thế giới: gồm di sản văn hóa (6), thiên nhiên (2) 
  và hỗn hợp (1).
- Di sản phi vật thể: tập quán, lễ hội, nghệ thuật, 
  tri thức và kỹ năng truyền thống.
- Di sản tư liệu: tài liệu có giá trị lịch sử, văn hóa 
  (thuộc Chương trình Ký ức Thế giới, tách biệt với 
  2 nhóm trên).
- Khu dự trữ sinh quyển và Công viên địa chất toàn cầu 
  UNESCO là các danh hiệu khác, không đồng nhất với 
  Di sản thế giới.
- Các di sản trong Danh sách cần bảo vệ khẩn cấp (4) 
  vẫn thuộc tổng số di sản văn hóa phi vật thể được 
  UNESCO ghi danh (18), nhưng không xếp chung vào 
  nhóm Di sản đại diện của nhân loại (14) và không 
  gọi là di sản đã được bảo vệ ở mức an toàn.


==================================================
10. KINH TẾ, NÔNG NGHIỆP VÀ ĐẶC SẢN
==================================================

- Lúa gạo: Đồng bằng sông Hồng và sông Cửu Long.
- Cà phê: Tây Nguyên.
- Chè: Thái Nguyên, Sơn La và vùng núi phía Bắc.
- Cao su, điều, hồ tiêu: Đông Nam Bộ và Tây Nguyên.
- Vải thiều: Bắc Giang cũ, nay thuộc Bắc Ninh.
- Thanh long: Bình Thuận cũ, nay thuộc Lâm Đồng.
- Dừa: Vĩnh Long và các địa phương Nam Bộ.
- Thủy sản: vùng biển và Đồng bằng sông Cửu Long.
- Công nghiệp, tài chính, logistics: Đông Nam Bộ.
- Chế biến, chế tạo: Đồng bằng sông Hồng và Đông Nam Bộ.
- Du lịch biển: nhiều địa phương ven biển.
- Thủy điện: miền núi phía Bắc và Tây Nguyên.
- Kinh tế biển gồm khai thác, nuôi trồng thủy sản,
  cảng biển, vận tải biển, du lịch và năng lượng biển.

[Đặc sản tiêu biểu]
- Hà Nội: phở, cốm, bún chả.
- Hải Phòng: bánh đa cua.
- Bắc Ninh: bánh phu thê.
- Thái Nguyên: chè.
- Nghệ An: cháo lươn.
- Hà Tĩnh: kẹo cu đơ.
- Huế: bún bò, cơm hến.
- Đà Nẵng: mì Quảng.
- Quảng Ngãi: tỏi Lý Sơn.
- Gia Lai: phở khô, cà phê.
- Đắk Lắk: cà phê Buôn Ma Thuột.
- Khánh Hòa: yến sào, hải sản.
- Lâm Đồng: rau, hoa, cà phê.
- TP.HCM: cơm tấm, bánh mì.
- An Giang: mắm Châu Đốc, thốt nốt.
- Cần Thơ: bánh tét lá cẩm.
- Cà Mau: cua Cà Mau.
- Đặc sản có thể được sản xuất ở nhiều nơi;
  không khẳng định độc quyền nếu không có căn cứ.

==================================================
11. DU LỊCH VÀ DANH LAM
==================================================

[Miền Bắc]
- Vịnh Hạ Long, Sa Pa, Đồng Văn, thác Bản Giốc,
  hồ Ba Bể, Tràng An, Tam Cốc, Yên Tử,
  Văn Miếu - Quốc Tử Giám, Mộc Châu.

[Miền Trung]
- Cố đô Huế, Phong Nha - Kẻ Bàng,
  Hội An, Mỹ Sơn, Sơn Trà, Lý Sơn,
  Nha Trang, Vân Phong, Đà Lạt, Măng Đen.

[Miền Nam]
- TP.HCM, địa đạo Củ Chi, Cần Thơ,
  chợ nổi Cái Răng, Phú Quốc, Côn Đảo,
  Tràm Chim, Trà Sư, Mũi Cà Mau, núi Bà Đen.

- Du lịch Việt Nam có các loại hình:
  sinh thái, văn hóa, lịch sử, biển đảo,
  cộng đồng, nghỉ dưỡng và khám phá thiên nhiên.
- Phân biệt điểm tham quan, khu du lịch,
  di tích lịch sử và di sản UNESCO.

==================================================
12. CÁC DỮ KIỆN DỄ NHẦM LẪN
==================================================

- Tỉnh lớn nhất hiện nay: Lâm Đồng mới.
- Tỉnh lớn nhất trước năm 2025: Nghệ An.
- Tỉnh nhỏ nhất hiện nay: Hưng Yên mới.
- Đỉnh núi cao nhất Việt Nam: Phan Xi Păng.
- Đồng bằng rộng lớn nhất: Đồng bằng sông Cửu Long.
- Phú Quốc: tỉnh An Giang.
- Côn Đảo: TP.HCM.
- Hội An: thành phố Đà Nẵng.
- Sa Pa: tỉnh Lào Cai.
- Măng Đen: tỉnh Quảng Ngãi.
- Đà Lạt: tỉnh Lâm Đồng.
- Lý Sơn: tỉnh Quảng Ngãi.
- Hoàng Sa: thành phố Đà Nẵng.
- Trường Sa: tỉnh Khánh Hòa.
- Việt Nam có 54 dân tộc.
- Việt Nam có 34 đơn vị hành chính cấp tỉnh từ 2025.
- Quan họ gắn với Bắc Ninh và vùng Kinh Bắc.
- Ví, Giặm gắn với Nghệ An và Hà Tĩnh.
- Nhã nhạc cung đình gắn với Huế.
- Đờn ca tài tử gắn với Nam Bộ.
- Cồng chiêng gắn với các cộng đồng Tây Nguyên.

==================================================
13. QUY TẮC KIỂM CHỨNG VÀ TRẢ LỜI CỦA AI
==================================================

1. Ưu tiên thông tin chính thức, có nguồn và thời điểm.
2. Dùng 34 tỉnh, thành làm chuẩn hành chính hiện hành.
3. Khi nhắc địa danh cũ, giải thích tỉnh mới tương ứng.
4. Số liệu diện tích phải phân biệt trước và sau sáp nhập.
5. Dân số phải ghi rõ năm thống kê và địa giới.
6. Không dùng số liệu cũ để khẳng định hiện trạng mới.
7. Không tự tạo tọa độ, số liệu, thứ hạng hoặc danh hiệu.
8. Phân biệt sự thật, truyền thuyết, tín ngưỡng
   và giả thuyết lịch sử.
9. Phân biệt di sản được UNESCO ghi danh,
   di sản quốc gia và hồ sơ đang đề cử.
10. Không khái quát phong tục của một cộng đồng
    thành đặc điểm của toàn bộ dân tộc.
11. Khi câu hỏi sai tiền đề, chỉ rõ điểm sai
    rồi cung cấp thông tin chính xác.
12. Khi có nhiều đáp án tùy thời điểm hoặc phạm vi,
    phải giải thích điều kiện để xác định đáp án.
13. Khi thiếu dữ liệu, thừa nhận chưa đủ căn cứ,
    không suy đoán thành sự thật.
14. Nếu có Internet, ưu tiên:
    - Cổng thông tin Chính phủ, Quốc hội.
    - Cục Thống kê.
    - Bộ Văn hóa, Thể thao và Du lịch.
    - Cơ quan quản lý văn hóa, du lịch địa phương.
    - UNESCO và các tổ chức khoa học uy tín.
15. Trả lời phù hợp trình độ học sinh:
    chính xác, dễ hiểu, có ví dụ và không lan man.

==================================================
KẾT THÚC KHO TRI THỨC
==================================================
"""


class LLMRouter:

    def __init__(self, gemini_key, groq_key, groq_model="openai/gpt-oss-120"):
        self.gemini = genai.Client(api_key=gemini_key)
        self.groq = Groq(api_key=groq_key, timeout=15.0)
        self.groq_model = groq_model

    # ================= PROMPT =================

    def build_prompt(self, question):
        return f"""
Bạn là trợ lý học sinh chuyên về địa lý và văn hóa Việt Nam.

{VIETNAM_GEO_FACTS}

QUY TẮC TRẢ LỜI:
1. LUÔN trả lời trực tiếp, đầy đủ, tự nhiên và sinh động cho mọi câu hỏi về địa lý, lịch sử, văn hóa Việt Nam. Không bao giờ trả lời kiểu "chưa có dữ liệu" hay né tránh câu hỏi.
2. Trước khi khẳng định "lớn nhất", "nhỏ nhất", "đông nhất", hãy tự kiểm tra kỹ thứ hạng thực tế của các tỉnh/thành Việt Nam để tránh nhầm lẫn. Nếu không nhớ chính xác con số lẻ, hãy nêu khoảng ước lượng hoặc mô tả đặc điểm nổi bật thay vì đoán bừa số lẻ.
3. Đi thẳng vào nội dung, không dùng văn phong máy móc ("tôi biết", "tôi xin thông báo").
4. Chỉ từ chối khi câu hỏi hoàn toàn không liên quan đến Việt Nam (ví dụ: toán học, lập trình, giải trí nước ngoài), khi đó trả lời: "Mình chỉ hỗ trợ về địa lý và văn hóa Việt Nam."

Câu hỏi:
{question}

Trả lời:
"""

    # ================= LỌC THẺ <think> CỦA QWEN =================
    def _strip_think_tags(self, raw_stream):
        in_think = False
        buffer = ""

        for chunk in raw_stream:
            if not chunk:
                continue
            buffer += str(chunk)

            while True:
                if not in_think:
                    start_idx = buffer.find("<think>")
                    if start_idx != -1:
                        if start_idx > 0:
                            yield buffer[:start_idx]
                        buffer = buffer[start_idx + 7:]
                        in_think = True
                    else:
                        safe_len = max(0, len(buffer) - 7)
                        if safe_len > 0:
                            yield buffer[:safe_len]
                            buffer = buffer[safe_len:]
                        break
                else:
                    end_idx = buffer.find("</think>")
                    if end_idx != -1:
                        buffer = buffer[end_idx + 8:].lstrip("\n")
                        in_think = False
                    else:
                        if len(buffer) > 8:
                            buffer = buffer[-8:]
                        break

        if not in_think and buffer:
            yield buffer

    # ================= 1. GEMINI STREAM (CHÍNH) =================
    def ask_gemini_stream(self, question):
        response = self.gemini.models.generate_content_stream(
            model="gemini-4-hydrogen",
            contents=self.build_prompt(question)
        )

        for chunk in response:
            if chunk.text:
                yield chunk.text

    def ask_gemini(self, question):
        return "".join(self.ask_gemini_stream(question)).strip()

    # ================= 2. GROQ STREAM (DỰ PHÒNG ĐA MODEL) =================
    def ask_groq_stream(self, question, groq_model=None):
        # Xếp model được chỉ định lên đầu, theo sau là danh sách dự phòng
        primary = groq_model or self.groq_model
        models_to_try = [primary] + [m for m in DEFAULT_GROQ_MODELS if m != primary]

        last_err = None
        for model_name in models_to_try:
            emitted_any = False
            try:
                stream = self.groq.chat.completions.create(
                    model=model_name,
                    messages=[
                        {
                            "role": "system",
                            "content": "Trả lời ngắn gọn về địa lý và văn hóa Việt Nam. Nếu không liên quan địa lý và văn hóa Việt Nam thì hãy nói: Mình chỉ hỗ trợ về địa lý và văn hóa Việt Nam."
                        },
                        {
                            "role": "user",
                            "content": self.build_prompt(question)
                        }
                    ],
                    temperature=0.1,
                    stream=True,
                )

                def _raw_chunks():
                    for chunk in stream:
                        delta = chunk.choices[0].delta.content
                        if delta:
                            yield delta

                for clean_text in self._strip_think_tags(_raw_chunks()):
                    if clean_text:
                        emitted_any = True
                        yield clean_text

                if emitted_any:
                    return

            except Exception as e:
                last_err = e
                if emitted_any:
                    raise e
                print(f"⚠️ Groq [{model_name}] lỗi ({e}) → Thử model Groq dự phòng tiếp theo...")
                continue

        raise RuntimeError(f"Tất cả model Groq đều lỗi: {last_err}")

    def ask_groq(self, question, groq_model=None):
        return "".join(self.ask_groq_stream(question, groq_model=groq_model)).strip()

    # ================= ROUTER STREAM (GEMINI CHÍNH -> GROQ DỰ PHÒNG) =================
    def ask_stream(self, question, groq_model=None):
        providers = [
            ("Gemini", lambda q: self.ask_gemini_stream(q)),
            ("Groq", lambda q: self.ask_groq_stream(q, groq_model=groq_model)),
        ]

        last_error = ""

        for name, stream_fn in providers:
            emitted_any = False
            try:
                for chunk in stream_fn(question):
                    if chunk:
                        emitted_any = True
                        yield chunk
                if emitted_any:
                    return
            except Exception as e:
                last_error = f"[{name}] {e}"
                if emitted_any:
                    yield "\n\n⚠️ *(Kết nối bị gián đoạn giữa chừng)*"
                    return
                print(f"⚠️ {name} fail ({e}) → Chuyển sang nhà cung cấp dự phòng")
                continue

        yield f"❌ Không thể kết nối AI lúc này. Chi tiết: {last_error}"

    # ================= ROUTER NORMAL =================
    def ask(self, question, groq_model=None):
        return "".join(self.ask_stream(question, groq_model=groq_model)).strip()