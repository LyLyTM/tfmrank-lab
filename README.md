# tfmrank-lab

Kiểm toán exact-Fraction abstract arXiv:2612.46070 — *TFM-Rank:
Efficient In-Context Learning to Rank with Tabular Foundation Models*
(Maojun Sun, Yancheng Yuan, Binyan Jiang, Ruijian Han, Jian Huang, nộp
29/12/2026). Chỉ đọc abstract, không tái lập thí nghiệm gốc.

TFM-Rank xếp hạng bằng tabular foundation model trong cửa sổ ngữ cảnh
hạn chế, gồm ba thành phần: gom cụm truy vấn thích ứng theo đặc trưng
ứng viên, nén có neo giữ tương phản liên quan trong cùng truy vấn, và
adapter xếp hạng dùng chung huấn luyện trên sở thích cặp để tinh chỉnh
dự đoán của TFM đóng băng. Biến thể Lite bỏ adapter (training-free) để
giảm chi phí chuẩn bị offline. Trên 8 benchmark tìm kiếm/gợi ý × 7 ngân
sách ngữ cảnh, TFM-Rank đứng đầu trong 28 cấu hình với NDCG@10 trung
bình 0,7167, Lite đạt 0,7082; cả hai được nói là nằm trên biên Pareto
độ chính xác–thời gian. Với TabPFN-3.5, xếp hạng 160 truy vấn nhanh
hơn truy hồi từng truy vấn 7,3 lần (bản đầy đủ) và 48,7 lần (Lite).
Abstract không nêu tên benchmark, giá trị ngân sách ngữ cảnh, điểm
từng ô, khoảng cách tới cấu hình thứ hai, thời gian tuyệt đối/phần
cứng, ngân sách ngữ cảnh của phép đo 160 truy vấn, chi phí chuẩn bị
offline có tính vào speedup hay không, hay khoảng tin cậy.

## Phát hiện

- **Khoảng cách Lite chỉ 0,0085 NDCG nhưng là 3,00% phần trần còn
  lại**: Lite giữ 7082/7167 ≈ 98,81% điểm của bản đầy đủ (chênh tương
  đối 85/7167 ≈ 1,19%), đồng thời khoảng cách bằng 85/2833 ≈ 3,00%
  khoảng trống từ 0,7167 tới 1,0. Cả hai cách đọc đều đúng; abstract
  không cho độ lệch giữa các benchmark nên không biết 0,0085 là nhiễu
  hay hệ thống. Khoảng cách bằng 85 đơn vị làm tròn 4 chữ số thập
  phân, nên không phải artefact làm tròn.
- **Trung bình che được tập trung hoàn toàn**: lưới đánh giá là
  8 × 7 = 56 ô (28 cấu hình × 56 = 1.568 ô-cấu hình nếu chạy đủ lưới).
  Cùng một khoảng cách trung bình 0,0085 tương thích với thua đều
  khắp nơi, hoặc thua đúng một benchmark 0,0680 rồi hòa 7 benchmark
  còn lại, thua một ngân sách ngữ cảnh 0,0595, hay thua một ô duy
  nhất 0,4760. "Đứng đầu trong 28 cấu hình" cũng vậy: khoảng cách tới
  cấu hình thứ hai không được in, có thể nhỏ tới mức làm tròn, và
  hạng nhất theo trung bình không nói thắng bao nhiêu ô.
- **6,67 lần nhanh hơn giữa hai biến thể chỉ là 11,65 điểm phần trăm
  thời gian nền**: bản đầy đủ tốn 10/73 ≈ 13,70% thời gian truy hồi
  từng truy vấn, Lite tốn 10/487 ≈ 2,05%; tỉ lệ 487/73 ≈ 6,67 lần
  nghe lớn nhưng phần tiết kiệm thêm so với nền chỉ 4140/35551 ≈
  11,65%. Theo đơn vị truy vấn nền, 160 truy vấn tốn 1600/73 ≈ 21,92
  (đầy đủ) và 1600/487 ≈ 3,29 (Lite) truy-vấn-tương-đương.
- **"Trên biên Pareto" gần như tự động với bản đầy đủ**: cấu hình
  chính xác nhất trong 28 cấu hình thì không cấu hình nào vừa nhanh
  hơn vừa chính xác hơn được, nên nằm trên biên Pareto là hệ quả của
  hạng nhất, không phải bằng chứng thêm. Với Lite, khẳng định biên
  Pareto cần thời gian của 26 cấu hình còn lại — abstract không in
  thời gian nào ngoài hai speedup so với truy hồi từng truy vấn.
- **Speedup đo trên một mẻ 160 truy vấn, một backbone**: gom cụm và
  nén dùng chung ngữ cảnh nên lợi thế lớn dần theo độ chồng lấp và
  cỡ mẻ; 7,3/48,7 lần không phải hằng số theo truy vấn. Mô hình khấu
  hao đồ chơi: nếu chuẩn bị offline tốn P truy-vấn-tương-đương nền
  thì speedup hiệu dụng trên 160 truy vấn tụt từ 7,30 lần (P = 0)
  xuống 4,22 lần (P = 16) và 0,88 lần — chậm hơn nền — khi P = 160;
  ở 16.000 truy vấn cùng P = 160 cho 6,80 lần. Abstract nói Lite
  "giảm đáng kể chi phí chuẩn bị offline" nhưng không định lượng và
  không nói chi phí đó có nằm trong phép đo speedup hay không, nên
  chưa quy được speedup về chi phí vận hành thật.
- **Adapter là phần duy nhất khác nhau mà không có ablation số**:
  Lite bỏ adapter và mất 0,0085 NDCG nhưng nhanh hơn 6,67 lần; hai
  thành phần còn lại (gom cụm, nén có neo) không có đóng góp riêng
  trong abstract, nên không phân biệt được adapter đáng giá 0,0085
  hay gom cụm/nén mới là phần gánh toàn bộ lợi thế so với 26 cấu
  hình còn lại.

## Chạy

```bash
python3 benchmark.py
python3 -m unittest test_tfmrank_lab -v
```

Thư viện chuẩn thuần, số học exact `Fraction`.

---

*English summary: exact-Fraction audit of the TFM-Rank abstract
(arXiv:2612.46070). The Lite gap is 0.0085 NDCG@10 — 1.19% relative
(Lite keeps 98.81%) yet 3.00% of the remaining headroom to 1.0, and
85 rounding units, so not a rounding artefact; the same mean gap is
consistent with losing one benchmark by 0.0680, one context budget by
0.0595, or one of 56 grid cells by 0.4760 with ties elsewhere, and
the margin over the second of 28 configurations is not reported.
Lite is 487/73 ≈ 6.67× faster than the full variant, but that is only
11.65 pp of baseline time (13.70% → 2.05%); "on the Pareto frontier"
is automatic for the most accurate configuration. Speedups come from
one 160-query batch on TabPFN-3.5 with offline preparation cost
unquantified — a toy amortisation shows the 7.3× collapsing below 1×
at that batch size if preparation costs 160 baseline-query
equivalents. Abstract only; no original experiment reproduced.*
