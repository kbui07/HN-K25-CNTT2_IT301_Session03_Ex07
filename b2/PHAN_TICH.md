
# Phân tích lỗi: số dư tiết kiệm online

## 1. Chạy tay balance_after(10000000, 6, 3)

Mã hiện tại tính lãi mỗi năm dựa trên số tiền gửi ban đầu (principal), không phải số dư đầu năm trước đó.
| Tầng (years) | Giá trị trả về | Lãi được tính trên |
|---|---:|---:|
| 1 | 10.600.000 | 10.000.000 |
| 2 | 11.200.000 | 10.000.000 |
| 3 | 11.800.000 | 10.000.000 |

Giải thích:
- Năm 1: 10.000.000 + 600.000 = 10.600.000đ.
- Năm 2: 10.600.000 + 600.000 = 11.200.000đ.
- Năm 3: 11.200.000 + 600.000 = 11.800.000đ.

Vì sao năm 1 vẫn đúng: Vì ở năm đầu tiên, số dư đầu năm chính là số tiền gửi ban đầu (principal). Do đó, tính lãi trên principal vẫn cho kết quả chính xác.

## 2. Phần ghép đúng
Phải tính lãi trên số dư của năm trước, sau đó cộng tiền lãi vào số dư đó.
Phần ghép đúng:
```python
previous_balance = balance_after(principal, rate, years - 1)
return previous_balance + previous_balance * rate // 100
```
Kết quả sau khi sửa:
- Năm 1: 10.600.000đ.
- Năm 2: 11.236.000đ.
- Năm 3: 11.910.160đ.

## 3. years = 0 và cơ sở đúng
Với years = 0, mã hiện tại không có trường hợp cơ sở phù hợp.
Lời gọi tiếp theo lần lượt là:
- balance_after(10000000, 6, 0)
- balance_after(10000000, 6, -1)
- balance_after(10000000, 6, -2)
- ...
Hàm tiếp tục gọi đệ quy về số âm và cuối cùng gây ra RecursionError.
Cách sửa:
```python
if years == 0:
    return principal
```

## 4. Chạy tay history(10000000, 6, 2)

Mã hiện tại:
```python
return history(principal, rate, years - 1).append(balance_after(principal, rate, years))
```

Quá trình thực hiện:
- years = 0: trả về [10000000].
- years = 1: gọi append(10600000). List được sửa thành [10000000, 10600000], nhưng append() trả về None.
- years = 1: hàm history trả về None.
- years = 2: chương trình gọi None.append(...), gây ra AttributeError.

Tầng years = 1 trả về None vì list.append() chỉ sửa list tại chỗ, không trả về list mới.
Tầng years = 2 gây ra AttributeError vì đang gọi phương thức append() trên giá trị None.

## 5. history sau khi sửa; số lời gọi
Cách sửa:
```python
def history(principal, rate, years):
    if years == 0:
        return [principal]

    balances = history(principal, rate, years - 1)
    previous_balance = balances[-1]
    next_balance = previous_balance + previous_balance * rate // 100
    balances.append(next_balance)

    return balances
```

Giải thích:
- Trường hợp cơ sở trả về list chứa số tiền ban đầu.
- Mỗi tầng lấy số dư cuối cùng của năm trước.
- Tính số dư năm tiếp theo rồi thêm vào list.
- Cuối cùng trả về list đã cập nhật.

## 6. Làm tròn từng năm và làm tròn ở cuối
Phải làm tròn xuống từng năm vì quy định ngân hàng yêu cầu tiền lãi của từng năm phải được làm tròn xuống tới đồng trước khi cộng vào số dư và chuyển sang năm tiếp theo.
Nếu chỉ làm tròn ở cuối, phần lẻ của tiền lãi các năm trước vẫn được giữ lại, dẫn đến kết quả khác quy định ngân hàng.

Giải thích:
Làm tròn từng năm:
- Năm 1: 999 + (999 * 7 // 100) = 1.068đ.
- Năm 2: 1.068 + (1.068 * 7 // 100) = 1.142đ.
Làm tròn ở cuối:
- 999 * 107 * 107 // 10000 = 1.143đ.
Hai cách cho kết quả khác nhau nên phải thực hiện phép chia lấy phần nguyên // 100 ngay trong từng năm.
