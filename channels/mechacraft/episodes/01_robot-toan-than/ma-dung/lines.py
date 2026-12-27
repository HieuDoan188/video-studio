import os,sys;sys.path.append('/tmp/st')
R=[('hai mươi ba','23'),('một mét tư','1,4 m'),('sáu mươi độ','60°'),('từ bảy mươi xuống gần sáu mươi mốt xăng ti mét','từ 70 cm xuống gần 61 cm'),('Hơn chín xăng ti mét','Hơn 9 cm'),('một ki lô gam','1 kg'),('bốn phẩy chín niu tơn mét','4,9 N·m'),('hai ki lô gam','2 kg'),('sáu mươi xăng ti mét','60 cm'),('mười một phẩy tám niu tơn mét','11,8 N·m'),('la de','laser'),('Bơ cơ li Hiu ma noi Lai','Berkeley Humanoid Lite'),('hai trăm năm mươi','250'),('G một của U ni tri','G1 của Unitree'),('bốn mươi ba','43'),('mười tám trong hai mươi','18 trong 20'),('Át lát của Bót tơn Đai na mích','Atlas của Boston Dynamics'),('năm mươi sáu','56'),('năm mươi ki lô gam','50 kg'),('Mecha Craft','MechaCraft'),('ca mê ra','camera'),('Rô bốt','Robot'),('rô bốt','robot')]
def s(x):
    for a,b in R:x=x.replace(a,b)
    return x
T=[
('o1','Rô bốt này chỉ làm hai việc: đi, và bê một chiếc hộp. Với con người, đó là việc gần như không phải nghĩ. Còn rô bốt cần tới hai mươi ba khớp, mỗi khớp có một động cơ riêng.'),
('o2','Vì sao phải nhiều như vậy? Nếu bỏ đi một khớp, rô bốt sẽ mất điều gì? Ta mở cả rô bốt ra để tìm câu trả lời.'),
('v1','Đây là một rô bốt hình người, cao khoảng một mét tư. Mô hình do kênh tự thiết kế theo nguyên lý, với cách bố trí khớp giống một số rô bốt thật cùng cỡ.'),
('v2','Khi bung ra, ta thấy năm nhóm chính. Khung xương để chịu lực. Các khớp để tạo chuyển động. Pin để cấp năng lượng. Máy tính để ra lệnh. Và các cảm biến, để rô bốt biết mình đang ở tư thế nào.'),
('a1','Bắt đầu từ khung xương. Khung thường làm bằng hợp kim nhôm, vì rô bốt phải tự mang trọng lượng của chính nó. Khung nặng thêm, thì mọi khớp bên dưới đều phải khỏe hơn.'),
('a2','Các thanh khung được làm rỗng. Cùng một lượng vật liệu, ống rỗng to chống uốn tốt hơn thanh đặc nhỏ, và khoảng trống ở giữa dành cho dây điện.'),
('b1','Nối các đoạn khung với nhau là các khớp. Trong mỗi khớp có động cơ, hộp giảm tốc, ổ lăn đỡ trục, và bộ đo góc quay. Động cơ quay nhanh nhưng lực xoắn nhỏ. Hộp giảm tốc làm nó quay chậm lại, đổi lấy lực xoắn lớn hơn.'),
('b2','Mỗi khớp như vậy chỉ quay quanh một trục. Trong kỹ thuật, ta nói nó có một bậc tự do. Vậy một bàn chân cần bao nhiêu bậc tự do?'),
('c1','Hãy nhìn bàn chân này. Nó có thể tiến và lùi, sang trái và sang phải, đi lên và đi xuống. Đó là ba hướng di chuyển.'),
('c2','Nó còn có thể gập mũi chân, nghiêng sang hai bên, và xoay mũi chân. Thêm ba hướng quay nữa. Tổng cộng là sáu.'),
('c3','Muốn đặt bàn chân đúng chỗ và đúng hướng, chân rô bốt phải điều khiển được cả sáu. Vì vậy mỗi chân cần ít nhất sáu khớp.'),
('d1','Ba khớp đầu nằm ở hông. Khớp thứ nhất đưa đùi ra trước và ra sau, để bước đi. Khớp thứ hai đưa chân sang ngang, để dồn trọng lượng từ chân này sang chân kia. Khớp thứ ba xoay cả chân, để rô bốt đổi hướng.'),
('d2','Khớp thứ tư là đầu gối. Việc của nó là làm cho chân ngắn lại. Vì sao cần như vậy?'),
('d3','Hai rô bốt này bước cùng một nhịp, nhưng rô bốt bên phải bị khóa gối. Chân của nó lúc nào cũng dài như nhau, nên khi đưa ra trước, bàn chân quệt xuống sàn.'),
('d4','Còn khi gối gập sáu mươi độ, khoảng cách từ hông tới cổ chân giảm từ bảy mươi xuống gần sáu mươi mốt xăng ti mét. Hơn chín xăng ti mét đó là khoảng trống để bàn chân đi qua.'),
('d5','Hai khớp cuối nằm ở cổ chân. Một khớp gập mũi chân, một khớp nghiêng bàn chân. Trên mặt sàn dốc, nếu không nghiêng được, bàn chân chỉ chạm đất ở một cạnh. Có khớp này, cả bàn chân áp xuống mặt sàn, và rô bốt đứng vững hơn.'),
('e1','Hai chân là mười hai khớp. Ở eo có thêm một khớp nữa, để thân trên xoay mà hai chân không phải bước.'),
('e2','Lên tới cánh tay. Vai có ba khớp, khuỷu tay một khớp, và cẳng tay một khớp xoay. Tổng cộng là năm.'),
('e3','Nhưng năm thì ít hơn sáu. Bàn tay đưa được tới tay nắm này, nhưng không xoay được đúng hướng để cầm.'),
('e4','Thêm hai khớp ở cổ tay, cánh tay có bảy khớp. Lúc này bàn tay chọn được cả vị trí lẫn hướng.'),
('e5','Bảy lại nhiều hơn sáu. Khớp dư đó dùng để làm gì? Bàn tay đứng yên, còn khuỷu tay vẫn đổi chỗ được. Nhờ vậy cánh tay tránh được vật cản. Cánh tay người cũng thường được mô tả bằng bảy bậc tự do như thế.'),
('e6','Trở lại rô bốt ban đầu. Hai chân mười hai khớp, eo một khớp, hai tay mười khớp. Cộng lại vừa đúng hai mươi ba.'),
('f1','Giờ ta nhìn vào thân. Khối nặng nhất ở đây là pin. Nó nằm giữa thân, chứ không nằm ở tay hay ở chân. Vì sao?'),
('f2','Hãy treo một ki lô gam ở bàn tay, cách vai nửa mét. Chỉ để giữ yên vật đó, khớp vai phải tạo ra mô men khoảng bốn phẩy chín niu tơn mét.'),
('f3','Bạn thử tính xem. Nếu vật nặng hai ki lô gam, và cách vai sáu mươi xăng ti mét, thì mô men là bao nhiêu?'),
('f4','Đáp án là khoảng mười một phẩy tám niu tơn mét, gấp hơn hai lần. Khối lượng càng ở xa khớp, khớp càng phải tạo ra mô men lớn. Vì thế những bộ phận nặng được dồn về thân.'),
('g1','Phía trên pin là máy tính. Còn cảm biến thì nằm ở nhiều nơi. Trên đầu có ca mê ra và máy đo khoảng cách bằng la de, để quan sát xung quanh. Trong thân có cảm biến quán tính, để biết thân đang nghiêng bao nhiêu. Và trong mỗi khớp có bộ đo góc quay.'),
('g2','Tất cả nối thành một vòng kín. Cảm biến gửi số đo về máy tính. Máy tính tính ra tư thế tiếp theo, rồi gửi lệnh tới từng khớp. Khớp quay, và cảm biến lại đo tiếp. Ở rô bốt mã nguồn mở Bơ cơ li Hiu ma noi Lai, máy tính trao đổi với các khớp hai trăm năm mươi lần mỗi giây.'),
('h1','Vậy có phải càng nhiều khớp càng tốt? Mỗi khớp thêm vào là thêm khối lượng, thêm dây, thêm chi phí, và thêm một chỗ có thể hỏng.'),
('h2','Vì thế, số khớp phụ thuộc vào công việc. Rô bốt G một của U ni tri có bản hai mươi ba khớp. Bản nhiều khớp nhất có bốn mươi ba, và mười tám trong hai mươi khớp tăng thêm nằm ở cổ tay và bàn tay.'),
('h3','Rô bốt Át lát của Bót tơn Đai na mích có năm mươi sáu bậc tự do. Nó được làm cho nhà máy, để vận chuyển và sắp xếp linh kiện, và có lúc nâng được vật nặng tới năm mươi ki lô gam.'),
('z1','Tóm lại, con số hai mươi ba không phải ngẫu nhiên. Mỗi chân sáu khớp, để đặt bàn chân đúng chỗ và đúng hướng. Eo một khớp, để xoay thân. Mỗi tay năm khớp, để đưa bàn tay tới nơi cần tới. Bớt khớp nào, rô bốt mất đúng chuyển động đó.'),
('z2','Nhưng mỗi khớp còn phải vừa khỏe, vừa chịu được va đập mỗi lần bàn chân chạm đất. Bên trong một khớp như vậy có gì? Tập sau, ta sẽ mở nó ra.'),
('z4','Mời bạn đăng ký kênh Mecha Craft để theo dõi cả loạt bài này.'),
]
L=[(i,t,s(t)) for i,t in T]
if __name__=='__main__':
    for l in L:print(l[0],l[2])
